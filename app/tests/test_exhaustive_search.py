"""The dashboard's opt-in exhaustive search: the flag travels on the plan, turns on the deep PubMed search and
caps the full-text reads at EXHAUSTIVE_FULL_TEXT_BUDGET even when the normal budget is unlimited."""
from models import MetaAnalysisPlan, PaperRecord


def _plan(exhaustive: bool) -> MetaAnalysisPlan:
    return MetaAnalysisPlan(
        research_question="q", treatment_label="t", control_label="c", outcome_description="o",
        search_queries=["q"], inclusion_criteria=["i"], exclusion_criteria=["e"],
        moderators_to_extract=[], positive_direction="p", exhaustive_search=exhaustive,
    )


def _papers(n):
    return [PaperRecord(id=f"p{i}", title=f"Paper {i}", abstract="", authors=[], year=2024, source="test",
                        pdf_url=f"https://example.test/{i}.pdf") for i in range(n)]


def _run(monkeypatch, tmp_path, plan, n=5):
    import agents.paper_reading_agent as paper_reading
    monkeypatch.setattr(paper_reading, "FULL_TEXT_FETCH_BUDGET", -1)          # unlimited, as on the live site
    monkeypatch.setattr(paper_reading, "EXHAUSTIVE_FULL_TEXT_BUDGET", 2)
    monkeypatch.setattr(paper_reading, "FULL_TEXT_USE_DATABASE_FALLBACKS", False)
    monkeypatch.setattr(paper_reading, "_download_and_extract", lambda url, paper_id="", output_dir="": f"text {url}")
    return paper_reading.fetch_fulltext_node({"papers_eligible": _papers(n), "output_dir": str(tmp_path), "plan": plan})


def test_exhaustive_run_caps_full_text_reads(monkeypatch, tmp_path):
    result = _run(monkeypatch, tmp_path, _plan(True))
    assert len(result["papers_eligible"]) == 2
    assert len(result["papers_no_fulltext"]) == 3


def test_exhaustive_flag_also_works_on_a_restored_plan_dict(monkeypatch, tmp_path):
    result = _run(monkeypatch, tmp_path, _plan(True).model_dump())
    assert len(result["papers_eligible"]) == 2


def test_normal_run_keeps_unlimited_budget(monkeypatch, tmp_path):
    result = _run(monkeypatch, tmp_path, _plan(False))
    assert len(result["papers_eligible"]) == 5


def test_plan_flag_defaults_off():
    assert MetaAnalysisPlan(**{k: v for k, v in _plan(False).model_dump().items() if k != "exhaustive_search"}).exhaustive_search is False
