"""Deep PubMed search (Cochrane-style), used by the search agent when DEEP_PUBMED_SEARCH is on.

The LLM writes ONE sensitive PubMed query from the review protocol, following the Cochrane Handbook (chapter 4):
    (condition / population block) AND (intervention block) AND (Cochrane highly sensitive RCT filter)
with MeSH terms and many free-text synonyms in each block and no outcome block. PubMed then checks the query
(record count, terms it does not know) and the LLM gets one revision with that feedback. All records are fetched
(PubMed Best Match order, up to DEEP_PUBMED_MAX_RECORDS) with their abstracts and returned as raw paper dicts with
source "pubmed_deep".

Unlike the keyword queries of the other sources, this retrieves hundreds to thousands of records per review. The LLM
title/abstract screen (agents/screening_agent.py) decides which of them go on to full-text retrieval, and
FULL_TEXT_FETCH_BUDGET caps how many full texts are read. The switch is off by default.
"""

from __future__ import annotations

import json
import logging
import os
import re
import time
from typing import Dict, List, Optional, Tuple

import requests

from config import DEEP_PUBMED_MAX_RECORDS
from models import MetaAnalysisPlan

logger = logging.getLogger(__name__)

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
# Same optional key as database_search.py: with it NCBI allows 10 requests/s instead of 3.
_NCBI_API_KEY = os.getenv("NCBI_API_KEY", "")
_NCBI_DELAY = 0.11 if _NCBI_API_KEY else 0.35
SOURCE = "pubmed_deep"

SYSTEM_PROMPT = """You are an information specialist building a highly sensitive PubMed search for a systematic review of
intervention studies, following the Cochrane Handbook (chapter 4). Write ONE PubMed query:
  (condition / population block) AND (intervention block) AND (Cochrane Highly Sensitive Search Strategy for RCTs,
  PubMed sensitivity-maximizing version)
- Each concept block: OR together MeSH terms ("Term"[Mesh]) and many free-text synonyms in [tiab] (spelling variants,
  abbreviations, brand/generic drug names, truncation with *). Be generous: missing a synonym loses studies.
- Do NOT add an outcome block and do NOT restrict by comparator, unless the intervention is only defined by the
  comparison (e.g. surgical technique A vs B: then include both techniques in the intervention block).
- If the population is very broad (e.g. "adults"), leave the population block out instead of narrowing it.
- RCT filter to use exactly: (randomized controlled trial[pt] OR controlled clinical trial[pt] OR randomized[tiab] OR
  placebo[tiab] OR drug therapy[sh] OR randomly[tiab] OR trial[tiab] OR groups[tiab]) NOT (animals[mh] NOT humans[mh])
  Omit the filter only if the review explicitly includes non-randomized designs.
- No date or language limits. Valid PubMed syntax, balanced parentheses and quotes, AND/OR/NOT in capitals.
Answer ONLY with JSON: {"blocks": {"population": "...", "intervention": "...", "design": "..."}, "query": "...", "notes": "..."}"""

_PLAN_FIELDS = ("research_question", "treatment_label", "control_label", "outcome_description",
                "inclusion_criteria", "exclusion_criteria", "search_start_year")


def _eutil(name: str, **params) -> dict:
    params.setdefault("tool", "autosynthesis")
    if _NCBI_API_KEY:
        params["api_key"] = _NCBI_API_KEY
    params["retmode"] = "json"
    for attempt in range(5):
        try:
            r = requests.post(EUTILS + name, data=params, timeout=90)
            r.raise_for_status()
            time.sleep(_NCBI_DELAY)  # stay under NCBI's limit (3/s, or 10/s with an API key)
            return r.json()
        except Exception as exc:  # network hiccup or NCBI rate limit
            logger.debug(f"[DeepPubMed] {name} attempt {attempt + 1} failed: {exc}")
            time.sleep(2 + 3 * attempt)
    raise RuntimeError(f"PubMed {name} failed")


def _check(query: str) -> Tuple[int, List[str]]:
    """Number of PubMed records and the terms PubMed did not recognise (it silently drops them)."""
    res = _eutil("esearch.fcgi", db="pubmed", term=query, retmax=0).get("esearchresult", {})
    warn = res.get("warninglist") or {}
    err = res.get("errorlist") or {}
    bad = list(warn.get("quotedphrasesnotfound") or []) + list(err.get("phrasesnotfound") or [])
    return int(res.get("count") or 0), bad


def _parse_json(text: str) -> dict:
    text = (text or "").strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, flags=re.DOTALL)
        return json.loads(m.group(0)) if m else {}


def _ask_json(llm, messages: list, attempts: int = 3) -> dict:
    """LLM answer parsed as JSON. A malformed answer (seen with a ~5,600-character query) is sent back with the
    parse error and asked for again, instead of silently dropping the deep search for that review."""
    msgs = list(messages)
    for attempt in range(attempts):
        text = llm.invoke(msgs).content
        try:
            return _parse_json(text)
        except json.JSONDecodeError as exc:
            logger.warning(f"[DeepPubMed] answer was not valid JSON ({exc}); asking again ({attempt + 1}/{attempts}).")
            msgs = msgs + [("assistant", text or ""),
                           ("user", f"Your answer was not valid JSON ({exc}). Answer again with ONLY the JSON object, "
                                    "escaping any double quotes inside strings.")]
    raise ValueError("deep PubMed query: no valid JSON after retries")


def build_query(plan: MetaAnalysisPlan, llm) -> Dict:
    """LLM writes the query; PubMed checks it; one revision if it returns 0 or > 50,000 records or has unknown terms."""
    protocol = {k: getattr(plan, k, None) for k in _PLAN_FIELDS}
    messages = [("system", SYSTEM_PROMPT),
                ("user", "REVIEW PROTOCOL (from our planning agent):\n" + json.dumps(protocol, indent=1, default=str))]
    out = _ask_json(llm, messages)
    query = out.get("query", "")
    count, bad = _check(query) if query else (0, [])
    first = {"query": query, "count": count, "not_found": bad}
    if count == 0 or count > 50000 or bad:
        feedback = (f"PubMed feedback: the query returns {count} records."
                    + (f" These terms were not found in PubMed and were dropped: {bad}." if bad else "")
                    + " Revise the query (fix invalid terms; if 0 records the query is too narrow or broken; if more than "
                      "50000 it is too broad) and answer with the same JSON format.")
        messages += [("assistant", json.dumps(out)), ("user", feedback)]
        try:
            revised = _ask_json(llm, messages)
        except ValueError:
            revised = {}  # keep the first query rather than losing the search
        if revised.get("query"):
            out = revised
            query = out["query"]
            count, bad = _check(query)
    return {"query": query, "count": count, "not_found": bad, "blocks": out.get("blocks"),
            "notes": out.get("notes"), "first_attempt": first, "revised": first["query"] != query}


def fetch_abstracts(pmids: List[str]) -> Dict[str, str]:
    """Abstracts by PMID (PubMed efetch XML, 200 per request); structured abstracts are joined with their labels."""
    import xml.etree.ElementTree as ET
    out: Dict[str, str] = {}
    for i in range(0, len(pmids), 200):
        chunk = pmids[i:i + 200]
        for attempt in range(5):
            try:
                data = {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml", "tool": "autosynthesis"}
                if _NCBI_API_KEY:
                    data["api_key"] = _NCBI_API_KEY
                r = requests.post(EUTILS + "efetch.fcgi", timeout=120, data=data)
                r.raise_for_status()
                time.sleep(_NCBI_DELAY)
                root = ET.fromstring(r.content)
                break
            except Exception as exc:
                logger.debug(f"[DeepPubMed] efetch attempt {attempt + 1} failed: {exc}")
                time.sleep(2 + 3 * attempt)
        else:
            continue  # this chunk keeps empty abstracts; screening then keeps the records (fail open)
        for art in root.iter("PubmedArticle"):
            pid = art.findtext(".//MedlineCitation/PMID") or ""
            parts = []
            for t in art.iter("AbstractText"):
                txt = "".join(t.itertext()).strip()
                if txt:
                    parts.append(f"{t.get('Label')}: {txt}" if t.get("Label") else txt)
            if pid and parts:
                out[pid] = "\n".join(parts)
    return out


def fetch_records(query: str, max_records: int = DEEP_PUBMED_MAX_RECORDS, with_abstracts: bool = True) -> List[Dict]:
    """All PMIDs of the query (up to max_records) with title, DOI and year. PubMed's esearch returns at most 9,999
    records per query, so larger result sets are split into publication-year ranges that each stay below that."""
    pmids: List[str] = []

    def collect(lo: int, hi: int) -> None:
        if len(pmids) >= max_records:
            return
        q = f'({query}) AND ("{lo}"[dp] : "{hi}"[dp])'
        res = _eutil("esearch.fcgi", db="pubmed", term=q, retmax=0).get("esearchresult", {})
        n = int(res.get("count") or 0)
        if n == 0:
            return
        if n > 9999 and hi > lo:
            mid = (lo + hi) // 2
            collect(mid + 1, hi)   # newer records first
            collect(lo, mid)
            return
        ids = _eutil("esearch.fcgi", db="pubmed", term=q, sort="relevance",
                     retmax=min(9999, max_records - len(pmids))).get("esearchresult", {}).get("idlist") or []
        pmids.extend(i for i in ids if i not in seen)
        seen.update(ids)

    seen: set = set()
    total = int(_eutil("esearch.fcgi", db="pubmed", term=query, retmax=0).get("esearchresult", {}).get("count") or 0)
    if total <= 9999 or max_records <= 9999:
        # one request, PubMed Best Match order: a cap keeps the most relevant records
        pmids = _eutil("esearch.fcgi", db="pubmed", term=query, sort="relevance",
                       retmax=min(9999, max_records)).get("esearchresult", {}).get("idlist") or []
    else:
        collect(1800, time.gmtime().tm_year + 1)
    pmids = pmids[:max_records]
    abstracts = fetch_abstracts(pmids) if with_abstracts else {}
    records = []
    for i in range(0, len(pmids), 200):
        chunk = pmids[i:i + 200]
        summ = _eutil("esummary.fcgi", db="pubmed", id=",".join(chunk)).get("result", {})
        for pid in chunk:
            rec = summ.get(pid) or {}
            doi = next((a.get("value") for a in rec.get("articleids", []) if a.get("idtype") == "doi"), "")
            year = re.match(r"\d{4}", rec.get("pubdate", "") or "")
            records.append({
                "id": f"pubmed:{pid}",
                "title": (rec.get("title") or "").strip(),
                "abstract": abstracts.get(pid, ""),
                "authors": [a.get("name") for a in rec.get("authors", []) if a.get("name")],
                "year": int(year.group(0)) if year else 0,
                "doi": doi or None,
                "pmid": pid,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pid}/",
                "source": SOURCE,
            })
    return records


def deep_pubmed_search(plan: MetaAnalysisPlan, llm) -> Tuple[List[Dict], Dict]:
    """Returns (raw paper dicts, query info). Never raises: a failure returns no records and the error."""
    try:
        info = build_query(plan, llm)
        records = fetch_records(info["query"]) if info["query"] and info["count"] else []
        info["n_fetched"] = len(records)
        logger.info(f"[DeepPubMed] query returns {info['count']} records; fetched {len(records)}"
                    f"{' (revised after PubMed feedback)' if info['revised'] else ''}.")
        return records, info
    except Exception as exc:
        logger.warning(f"[DeepPubMed] failed: {exc}")
        return [], {"error": str(exc)}
