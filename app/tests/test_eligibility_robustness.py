"""agents/eligibility_agent.py: the full text sent to the LLM is capped (a parsed book can run to millions of
characters) and a failed LLM call keeps the paper instead of failing the whole run. LLM mocked: no network."""
from unittest.mock import MagicMock, patch

import pipeline_graph  # noqa: F401  (agents import it back)
import agents.eligibility_agent as ea
from models import MetaAnalysisPlan, PaperRecord


def _plan():
    return MetaAnalysisPlan(research_question="q", treatment_label="t", control_label="c", outcome_description="o",
                            positive_direction="p", search_queries=[], inclusion_criteria=["i"],
                            exclusion_criteria=["e"], moderators_to_extract=[])


def _run(papers, agent):
    with patch.object(ea, "create_react_agent", return_value=agent):
        return ea.eligibility_node({"plan": _plan(), "papers_eligible": papers})


def test_failed_llm_call_keeps_the_paper_and_run_continues():
    agent = MagicMock(); agent.invoke.side_effect = RuntimeError("context length exceeded")
    out = _run([PaperRecord(id="p1", title="t", abstract="a", year=2020, source="s", full_text="x" * 10)], agent)
    assert [p.id for p in out["papers_eligible"]] == ["p1"] and out["n_eligibility_excluded"] == 0


def test_full_text_is_capped_before_the_llm_call():
    agent = MagicMock(); agent.invoke.return_value = {"messages": []}
    _run([PaperRecord(id="p1", title="t", abstract="a", year=2020, source="s", full_text="y" * 5_000_000)], agent)
    sent = agent.invoke.call_args[0][0]["messages"][0][1]
    assert "y" * ea._MAX_FULL_TEXT_CHARS in sent and "y" * (ea._MAX_FULL_TEXT_CHARS + 1) not in sent
