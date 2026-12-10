"""Title/abstract screening (agents/screening_agent.py): batched verdicts; kept records keep search order.
LLM mocked: no network."""
from types import SimpleNamespace
from unittest.mock import patch

import pipeline_graph  # noqa: F401  (agents import it back)
import agents.screening_agent as sa
from models import MetaAnalysisPlan, PaperRecord


def _plan():
    return MetaAnalysisPlan(research_question="Cranberry for recurrent UTI in women", treatment_label="cranberry",
                            control_label="placebo", outcome_description="symptomatic UTI",
                            positive_direction="fewer UTIs with cranberry", search_queries=["cranberry UTI trial"],
                            inclusion_criteria=["RCTs in women with recurrent UTI"], exclusion_criteria=["not an RCT"],
                            moderators_to_extract=["formulation"])


class FakeBound:
    """Answers each batch with the verdicts in `table` (keyed by title)."""
    def __init__(self, table, fail=False):
        self.table, self.fail, self.calls = table, fail, 0

    def invoke(self, messages):
        self.calls += 1
        if self.fail:
            raise RuntimeError("provider down")
        user = messages[-1][1]
        decisions = []
        for block in user.split("\n\n"):
            n = int(block[1:block.index("]")])
            title = block.split("Title: ", 1)[1].split("\n", 1)[0]
            decisions.append({"n": n, "decision": self.table[title], "reason": "r"})
        return SimpleNamespace(tool_calls=[{"name": "screening_decisions", "args": {"decisions": decisions}}])


def _run(papers, bound, batch=2):
    fake_llm = SimpleNamespace(bind_tools=lambda *a, **k: bound)
    with patch.object(sa, "llm", fake_llm), patch.object(sa.config, "SCREENING_BATCH_SIZE", batch), \
            patch.object(sa.config, "TITLE_ABSTRACT_SCREENING", True):
        return sa.title_abstract_screen_node({"plan": _plan(), "papers_eligible": papers})


def _p(i, full_text=None):
    return PaperRecord(id=f"p{i}", title=f"T{i}", abstract="a", year=2020, source="pubmed", full_text=full_text)


def test_kept_records_keep_search_order_and_excluded_recorded():
    table = {"T1": "include", "T2": "exclude", "T3": "include", "T4": "include", "T5": "include"}
    bound = FakeBound(table)
    out = _run([_p(i) for i in range(1, 6)], bound)
    assert [p.id for p in out["papers_eligible"]] == ["p1", "p3", "p4", "p5"]
    assert out["n_screened_excluded"] == 1 and out["screening_decisions"]["p2"]["decision"] == "exclude"
    assert bound.calls == 3                                                       # 5 records, batches of 2


def test_user_full_text_records_kept_and_failed_calls_keep_records():
    papers = [_p(1), _p(2, full_text="user pdf")]
    out = _run(papers, FakeBound({}, fail=True))
    assert [p.id for p in out["papers_eligible"]] == ["p1", "p2"] and out["n_screened_excluded"] == 0
