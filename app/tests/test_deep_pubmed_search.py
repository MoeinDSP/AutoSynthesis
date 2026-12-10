"""Deep PubMed search (utils/deep_pubmed_search.py), with PubMed and the LLM mocked: no network, no LLM calls."""
import json
import re
from types import SimpleNamespace
from unittest.mock import patch

import pipeline_graph  # noqa: F401  (agents import it back)
import utils.deep_pubmed_search as dps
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


def test_query_revised_once_when_pubmed_flags_unknown_terms():
    checks = {"bad query": (120, ['"cranberry tablet"[tiab]']), "good query": (340, [])}
    llm = FakeLLM(["bad query", "good query"])
    with patch.object(dps, "_check", side_effect=lambda q: checks[q]):
        info = dps.build_query(_plan(), llm)
    assert info["query"] == "good query" and info["count"] == 340 and info["revised"] is True
    assert info["first_attempt"]["not_found"] == ['"cranberry tablet"[tiab]']
    assert len(llm.calls) == 2 and "PubMed feedback" in llm.calls[1][-1][1]


def test_query_kept_when_pubmed_check_is_clean():
    llm = FakeLLM(["good query"])
    with patch.object(dps, "_check", return_value=(800, [])):
        info = dps.build_query(_plan(), llm)
    assert info["revised"] is False and len(llm.calls) == 1


def _fake_eutil(total, per_year):
    """esearch/esummary stand-in: `total` hits overall; a year-range query returns per_year hits per year."""
    def eutil(name, **p):
        term = p.get("term", "")
        if name == "esummary.fcgi":
            ids = p["id"].split(",")
            return {"result": {i: {"title": f"Trial {i}", "pubdate": "2020 Jan", "authors": [{"name": "A B"}],
                                   "articleids": [{"idtype": "doi", "value": f"10.1/{i}"}]} for i in ids}}
        if '[dp]' in term:
            lo, hi = (int(x) for x in re.search(r'"(\d{4})"\[dp\] : "(\d{4})"\[dp\]', term).groups())
            n = per_year * (hi - lo + 1)
            ids = [f"{y}{k:05d}" for y in range(lo, hi + 1) for k in range(per_year)]
            return {"esearchresult": {"count": str(n), "idlist": ids[: p.get("retmax", 0)]}}
        return {"esearchresult": {"count": str(total), "idlist": [str(k) for k in range(min(total, p.get("retmax", 0)))]}}
    return eutil


def test_small_result_set_is_fetched_in_one_request():
    with patch.object(dps, "_eutil", side_effect=_fake_eutil(total=250, per_year=0)):
        recs = dps.fetch_records("q", max_records=20000, with_abstracts=False)
    assert len(recs) == 250
    r = recs[0]
    assert r["source"] == "pubmed_deep" and r["id"] == f"pubmed:{r['pmid']}" and r["doi"].startswith("10.1/") and r["year"] == 2020


def test_large_result_set_is_split_by_year_and_capped():
    # 100 records per publication year from 1800 on (~22,800): above PubMed's 9,999 per-query limit -> split by year range
    import time
    years = time.gmtime().tm_year + 1 - 1800 + 1
    with patch.object(dps, "_eutil", side_effect=_fake_eutil(total=100 * years, per_year=100)):
        recs = dps.fetch_records("q", max_records=12000, with_abstracts=False)
    assert len(recs) == 12000 and len({r["pmid"] for r in recs}) == 12000


def test_failure_returns_no_records_instead_of_raising():
    with patch.object(dps, "build_query", side_effect=RuntimeError("PubMed down")):
        recs, info = dps.deep_pubmed_search(_plan(), FakeLLM([]))
    assert recs == [] and "PubMed down" in info["error"]


def test_abstracts_are_parsed_from_efetch_xml_with_section_labels():
    xml = b"""<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>11</PMID><Article><Abstract>
      <AbstractText Label="BACKGROUND">Cranberry may help.</AbstractText><AbstractText Label="RESULTS">Fewer UTIs.</AbstractText>
      </Abstract></Article></MedlineCitation></PubmedArticle>
      <PubmedArticle><MedlineCitation><PMID>12</PMID><Article/></MedlineCitation></PubmedArticle></PubmedArticleSet>"""
    resp = SimpleNamespace(content=xml, raise_for_status=lambda: None)
    with patch.object(dps.requests, "post", return_value=resp), patch.object(dps.time, "sleep"):
        out = dps.fetch_abstracts(["11", "12"])
    assert out == {"11": "BACKGROUND: Cranberry may help.\nRESULTS: Fewer UTIs."}


def test_malformed_json_answer_is_asked_again_instead_of_dropping_the_search():
    class Flaky:
        def __init__(self):
            self.calls = []
            self.answers = ['{"query": "a" "b"}', json.dumps({"query": "good query", "blocks": {}, "notes": ""})]

        def invoke(self, messages):
            self.calls.append(messages)
            return SimpleNamespace(content=self.answers.pop(0))
    llm = Flaky()
    with patch.object(dps, "_check", return_value=(800, [])):
        info = dps.build_query(_plan(), llm)
    assert info["query"] == "good query" and len(llm.calls) == 2
    assert "not valid JSON" in llm.calls[1][-1][1]
