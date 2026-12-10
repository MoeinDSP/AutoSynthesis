"""Embase search (utils/embase_search.py) with the Embase API and the LLM mocked: no network, no LLM calls."""
import json
from types import SimpleNamespace
from unittest.mock import patch

import pipeline_graph  # noqa: F401  (agents import it back)
import utils.embase_search as es
from models import MetaAnalysisPlan


def _plan():
    return MetaAnalysisPlan(research_question="Cranberry for recurrent UTI in women", treatment_label="cranberry",
                            control_label="placebo", outcome_description="symptomatic UTI",
                            positive_direction="fewer UTIs with cranberry", search_queries=["cranberry UTI trial"],
                            inclusion_criteria=["RCTs in women with recurrent UTI"], exclusion_criteria=["not an RCT"],
                            moderators_to_extract=["formulation"])


class FakeLLM:
    def __init__(self, queries):
        self.queries = list(queries)
        self.calls = []

    def invoke(self, messages):
        self.calls.append(messages)
        return SimpleNamespace(content=json.dumps({"query": self.queries.pop(0), "blocks": {}, "notes": ""}))


def _record(i, doi=True, pmid=True):
    """One record in the Embase Search JSON shape (sample payload on dev.elsevier.com)."""
    return {
        "itemInfo": {"itemIdList": {"pui": f"PUI{i}", "doi": f"10.1/{i}" if doi else None,
                                    "medl": f"{9000 + i}" if pmid else None}},
        "head": {"citationTitle": {"titleText": [{"ttltext": f"Cranberry trial {i}"}]},
                 "abstracts": {"abstracts": [{"para": [f"Background {i}.", "Methods."]}]}},
        "source": {"publicationYear": "2019", "sourceTitle": ["J Urol"]},
        "authorList": {"authors": [{"surname": "Smith", "initials": "J."}]},
    }


class FakeResponse:
    def __init__(self, payload, status=200):
        self.payload, self.status_code, self.text = payload, status, json.dumps(payload)

    def json(self):
        return self.payload

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(self.status_code)


def _fake_api(total):
    calls = []

    def post(url, headers=None, data=None, timeout=None):
        calls.append({"headers": headers, "data": data})
        start, count = int(data["start"]), int(data["count"])
        ids = range(start, min(total, start + count - 1) + 1)
        return FakeResponse({"header": {"hits": str(total)}, "results": [_record(i) for i in ids]})
    return post, calls


def test_parse_record_maps_fields():
    r = es.parse_record(_record(7))
    assert r["id"] == "embase:PUI7" and r["title"] == "Cranberry trial 7" and r["year"] == 2019
    assert r["doi"] == "10.1/7" and r["pmid"] == "9007" and r["source"] == "embase"
    assert r["abstract"] == "Background 7. Methods." and r["authors"] == ["Smith J."]
    assert r["url"] == "https://doi.org/10.1/7"


def test_parse_record_without_title_is_skipped():
    rec = _record(1)
    rec["head"]["citationTitle"] = {}
    assert es.parse_record(rec) is None


def test_fetch_pages_through_all_records_and_sends_key_in_header(monkeypatch):
    post, calls = _fake_api(450)
    monkeypatch.setattr(es.requests, "post", post)
    monkeypatch.setattr(es, "_DELAY", 0)
    records = es.fetch_records("q", "KEY123", max_records=20000)
    assert len(records) == 450 and len({r["id"] for r in records}) == 450
    assert [c["data"]["start"] for c in calls] == ["1", "201", "401"]
    assert all(c["headers"]["X-ELS-APIKey"] == "KEY123" for c in calls)
    assert all("KEY123" not in json.dumps(c["data"]) for c in calls)   # never in the query string / body


def test_fetch_respects_max_records(monkeypatch):
    post, _ = _fake_api(1000)
    monkeypatch.setattr(es.requests, "post", post)
    monkeypatch.setattr(es, "_DELAY", 0)
    assert len(es.fetch_records("q", "K", max_records=250)) == 250


def test_rejected_key_fails_fast_without_retries(monkeypatch):
    calls = []
    monkeypatch.setattr(es.requests, "post", lambda *a, **k: calls.append(1) or FakeResponse({}, status=401))
    records, info = es.embase_search(_plan(), FakeLLM(["q"]), "BAD")
    assert records == [] and "refused the key" in info["error"] and len(calls) == 1


def test_query_revised_once_when_embase_returns_nothing():
    counts = {"narrow query": 0, "good query": 640}
    llm = FakeLLM(["narrow query", "good query"])
    with patch.object(es, "count_records", side_effect=lambda q, k: counts[q]):
        info = es.build_query(_plan(), llm, "K")
    assert info["query"] == "good query" and info["count"] == 640 and info["revised"] is True
    assert len(llm.calls) == 2 and "Embase feedback" in llm.calls[1][-1][1]


def test_query_without_key_is_returned_unchecked():
    llm = FakeLLM(["some query"])
    with patch.object(es, "count_records", side_effect=AssertionError("no API call without a key")):
        info = es.build_query(_plan(), llm, "")
    assert info["query"] == "some query" and info["count"] is None and len(llm.calls) == 1


def test_prompt_contains_cochrane_embase_rct_filter():
    assert "'randomized controlled trial'/de" in es.SYSTEM_PROMPT and ":ti,ab,kw" in es.SYSTEM_PROMPT


def test_run_key_is_per_run_and_cleared(monkeypatch):
    monkeypatch.setattr(es, "EMBASE_API_KEY", "")
    es.set_run_key("/out/run1", "  userkey  ")
    assert es.api_key_for("/out/run1") == "userkey" and es.api_key_for("/out/run2") == ""
    es.clear_run_key("/out/run1")
    assert es.api_key_for("/out/run1") == ""
    monkeypatch.setattr(es, "EMBASE_API_KEY", "serverkey")
    assert es.api_key_for("/out/run1") == "serverkey"


def _search_state(tmp_path):
    return {"plan": _plan(), "output_dir": str(tmp_path)}


def _quiet_search(monkeypatch):
    import agents.search_agent as sa
    monkeypatch.setattr(sa, "_build_intent_queries_with_method", lambda plan: ([], "test"))
    monkeypatch.setattr(sa, "_save_search_queries", lambda *a, **k: None)
    monkeypatch.setattr(sa, "DEEP_PUBMED_SEARCH", False)
    monkeypatch.setattr(sa, "MANUAL_IMPORT_PATHS", ())
    return sa


def test_search_node_skips_embase_without_key(monkeypatch, tmp_path):
    sa = _quiet_search(monkeypatch)
    monkeypatch.setattr(es, "EMBASE_API_KEY", "")
    monkeypatch.setattr(sa, "run_embase", lambda *a: (_ for _ in ()).throw(AssertionError("Embase must not run")))
    assert sa.search_node(_search_state(tmp_path))["n_search_retrieved"] == 0


def test_search_node_adds_embase_records_with_run_key(monkeypatch, tmp_path):
    sa = _quiet_search(monkeypatch)
    monkeypatch.setattr(es, "EMBASE_API_KEY", "")
    seen = {}

    def fake_run_embase(plan, output_dir, key):
        seen["key"] = key
        return [es.parse_record(_record(i)) for i in range(3)], {}
    monkeypatch.setattr(sa, "run_embase", fake_run_embase)
    es.set_run_key(str(tmp_path), "userkey")
    try:
        out = sa.search_node(_search_state(tmp_path))
    finally:
        es.clear_run_key(str(tmp_path))
    assert seen["key"] == "userkey" and out["n_search_retrieved"] == 3
    assert {p.source for p in out["all_retrieved_papers"]} == {"embase"}


def test_dashboard_has_embase_key_box():
    import dashboard
    assert dashboard.RunRequest(prompt="q").embase_api_key == ""
    html = dashboard.HTML if hasattr(dashboard, "HTML") else open(dashboard.__file__).read()
    assert 'id="embase-key"' in html and 'type="password"' in html
