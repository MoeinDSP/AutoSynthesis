"""Title/abstract screening agent — Stage 2b (search mode).

Runs after the search (and after the optional paper-selection gate) and BEFORE
full-text retrieval, as in a standard PRISMA workflow: each found record is
judged from its title and abstract against the plan's research question and
eligibility criteria, and only records that may be eligible go on to the
(slow, expensive) full-text fetch. Full-text eligibility_node still makes the
final include/exclude decision afterwards.

The screen is deliberately permissive: a record is excluded only when the
title/abstract make it clear that it cannot answer the research question.
Missing or sparse abstracts, uncertain terminology, or a failed LLM call all
default to INCLUDE, so the screen can only remove clearly irrelevant records.

Excluded records are written to screening_decisions (stage "Screening" in
paper_tracking.csv and the PRISMA "records excluded" box) with the LLM's
short reason.

Records are screened in batches of SCREENING_BATCH_SIZE per LLM call.
"""

import logging
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, List

from langchain_core.tools import tool
from pydantic import BaseModel, Field

import config
from agents.llm import llm
from models import MetaAnalysisPlan, PaperRecord

logger = logging.getLogger(__name__)

# Abstracts are long enough for a screen; cap them so one odd record (e.g. a
# whole body of text in the abstract field) cannot blow up a request.
_MAX_ABSTRACT_CHARS = 6000


class _Verdict(BaseModel):
    n: int = Field(description="number of the record in this batch")
    decision: str = Field(description="'include' (may be eligible -> retrieve full text) or 'exclude' "
                                      "(clearly cannot answer the research question)")
    reason: str = Field(description="concise phrase (<= 8 words), e.g. 'different population', 'systematic review', "
                                    "'may meet criteria'")


@tool
def screening_decisions(decisions: List[_Verdict]) -> str:
    """Record the title/abstract screening verdict for EVERY record of the batch: one entry per record number,
    with decision and a concise reason."""
    return "screening_recorded"


def _system_prompt(plan: MetaAnalysisPlan) -> str:
    inc = "\n".join(f"  {i + 1}. {c}" for i, c in enumerate(plan.inclusion_criteria))
    exc = "\n".join(f"  - {c}" for c in plan.exclusion_criteria)
    return (
        "You are a systematic reviewer doing TITLE/ABSTRACT screening for a "
        "quantitative meta-analysis. Records you include will have their full "
        "text retrieved and assessed in detail later; records you exclude are "
        "dropped for good.\n\n"
        f"Research question: {plan.research_question}\n\n"
        f"Inclusion criteria:\n{inc}\n\n"
        f"Exclusion criteria:\n{exc}\n\n"
        "EXCLUDE only when the title/abstract make it CLEAR that the record cannot "
        "contribute data to this research question, for example: a different "
        "population, a different intervention or exposure, no eligible comparator, "
        "a study design the criteria rule out, a review / meta-analysis / protocol / "
        "editorial / commentary, an animal or in-vitro study, or a topic unrelated "
        "to the question.\n"
        "INCLUDE when the record may be eligible, or when you are unsure, or when "
        "the abstract is missing or too short to judge. The outcome of interest is "
        "often not mentioned in an abstract; do not exclude only because the "
        "abstract does not name it.\n\n"
        "You get several numbered records. Judge each record on its own. Call `screening_decisions` once, "
        "with exactly one entry per record number."
    )


_FAIL_OPEN = {"decision": "include", "reason": "screening call failed; kept for full-text review"}


def _screen_batch(bound, system_prompt: str, papers: List[PaperRecord]) -> List[Dict]:
    """One LLM call for a batch of records; records without a verdict, or a failed batch, are kept (fail open)."""
    blocks = []
    for i, p in enumerate(papers, 1):
        abstract = (p.abstract or "").strip()[:_MAX_ABSTRACT_CHARS]
        blocks.append(f"[{i}] Title: {p.title}\nYear: {p.year or 'unknown'}\n"
                      f"Abstract: {abstract or '[no abstract available]'}")
    user_msg = "\n\n".join(blocks)
    for attempt in range(2):
        try:
            msg = bound.invoke([("system", system_prompt), ("user", user_msg)])
            got: Dict[int, Dict] = {}
            for call in getattr(msg, "tool_calls", None) or []:
                if call.get("name") != "screening_decisions":
                    continue
                for d in (call.get("args") or {}).get("decisions") or []:
                    dec = str(d.get("decision", "")).strip().lower()
                    try:
                        n = int(d.get("n"))
                    except (TypeError, ValueError):
                        continue
                    if dec in ("include", "exclude"):
                        got[n] = {"decision": dec, "reason": str(d.get("reason", "")).strip()}
            if got:
                return [got.get(i, {**_FAIL_OPEN, "reason": "no verdict returned; kept for full-text review"})
                        for i in range(1, len(papers) + 1)]
        except Exception as exc:  # network / provider error: retry once, then fail open
            logger.warning(f"[Screening] batch of {len(papers)}: attempt {attempt + 1} failed: {exc}")
    return [dict(_FAIL_OPEN) for _ in papers]


def screen_records(plan: MetaAnalysisPlan, papers: List[PaperRecord]) -> List[Dict]:
    """Verdicts (decision, reason) for `papers`, in the same order."""
    size = max(1, config.SCREENING_BATCH_SIZE)
    bound = llm.bind_tools([screening_decisions], tool_choice="screening_decisions")
    sp = _system_prompt(plan)
    chunks = [papers[i:i + size] for i in range(0, len(papers), size)]
    with ThreadPoolExecutor(max_workers=max(1, config.SCREENING_WORKERS)) as pool:
        return [v for vs in pool.map(lambda c: _screen_batch(bound, sp, c), chunks) for v in vs]


def title_abstract_screen_node(state: dict) -> dict:
    """Stage 2b (search mode): LLM title/abstract screening before full-text fetch."""
    papers: List[PaperRecord] = list(state.get("papers_eligible", []))
    if not config.TITLE_ABSTRACT_SCREENING or not papers:
        return {}
    logger.info(f"=== STAGE 2b: Title/Abstract Screening ({len(papers)} records) ===")
    plan: MetaAnalysisPlan = state["plan"]

    # Records that already carry full text (PDFs the user added or attached at
    # the paper-selection gate) were chosen by the user -- never screen them out.
    to_screen = [p for p in papers if not p.full_text]
    verdicts = screen_records(plan, to_screen)
    verdict_by_id = {p.id: v for p, v in zip(to_screen, verdicts)}

    screening = dict(state.get("screening_decisions", {}))
    kept: List[PaperRecord] = []
    n_excluded = 0
    for p in papers:
        v = verdict_by_id.get(p.id)
        if v is None or v["decision"] == "include":
            kept.append(p)
            continue
        n_excluded += 1
        prev = screening.get(p.id, {})
        screening[p.id] = {
            **prev,
            "decision": "exclude",
            "reason": f"title/abstract screening: {v['reason'] or 'not eligible'}",
            "title": p.title,
            "source": prev.get("source", p.source),
        }
        logger.info(f"[Screening] excluded {p.id} — {p.title[:70]} ({v['reason']})")

    n_prev = state.get("n_screened_excluded", 0)
    n_prev = n_prev if isinstance(n_prev, int) and n_prev >= 0 else 0
    logger.info(f"[Screening] {len(kept)} records kept for full-text retrieval, {n_excluded} excluded.")
    return {
        "papers_eligible": kept,
        "screening_decisions": screening,
        "n_screened_excluded": n_prev + n_excluded,
    }
