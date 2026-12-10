"""Embase search (Cochrane-style), used by the search agent when an Embase API key is given.

The LLM writes ONE sensitive Embase query (embase.com syntax) from the review protocol, following the Cochrane
Handbook (chapter 4):
    (condition / population block) AND (intervention block) AND (Cochrane Embase RCT filter)
with Emtree terms ('term'/exp) and free-text synonyms (:ti,ab,kw) in each block and no outcome block. The same query
can be pasted into embase.com; with an API key it is run through Elsevier's Embase API
(https://api.elsevier.com/content/embase/article, 200 records per page, at most 6 requests per second), the API's
record count is fed back to the LLM for one revision, and all records (up to EMBASE_MAX_RECORDS) are returned as raw
paper dicts with source "embase". They join the other sources' records in the search agent (same de-duplication and
title/abstract screening).

The API key comes from the dashboard box (one run only, kept in memory and never written to disk or the run database)
or from EMBASE_API_KEY. Without a key nothing runs.
"""

from __future__ import annotations

import json
import logging
import threading
import time
from typing import Dict, List, Optional, Tuple

import requests

from config import EMBASE_API_KEY, EMBASE_INSTTOKEN, EMBASE_MAX_RECORDS
from models import MetaAnalysisPlan
from utils.deep_pubmed_search import _PLAN_FIELDS, _ask_json

logger = logging.getLogger(__name__)

EMBASE_URL = "https://api.elsevier.com/content/embase/article"
PAGE_SIZE = 200          # API maximum per request
_DELAY = 0.2             # stay under 6 requests per second
SOURCE = "embase"

RCT_FILTER = (
    "('crossover procedure'/de OR 'double blind procedure'/de OR 'randomized controlled trial'/de OR "
    "'single blind procedure'/de OR random*:ti,ab,kw OR factorial*:ti,ab,kw OR crossover*:ti,ab,kw OR "
    "(cross NEXT/1 over*):ti,ab,kw OR placebo*:ti,ab,kw OR (doubl* NEAR/1 blind*):ti,ab,kw OR "
    "(singl* NEAR/1 blind*):ti,ab,kw OR assign*:ti,ab,kw OR allocat*:ti,ab,kw OR volunteer*:ti,ab,kw) "
    "NOT (('animal'/exp OR 'nonhuman'/exp) NOT 'human'/exp)"
)

SYSTEM_PROMPT = f"""You are an information specialist building a highly sensitive Embase search (embase.com syntax) for a
systematic review of intervention studies, following the Cochrane Handbook (chapter 4). Write ONE Embase query:
  (condition / population block) AND (intervention block) AND (Cochrane RCT filter for Embase)
- Each concept block: OR together Emtree terms ('term'/exp, exploded; 'term'/de when explosion is too broad) and many
  free-text synonyms as word:ti,ab,kw (spelling variants, abbreviations, brand/generic drug names, truncation with *,
  phrases in quotes or with NEAR/n). Be generous: missing a synonym loses studies.
- Do NOT add an outcome block and do NOT restrict by comparator, unless the intervention is only defined by the
  comparison (e.g. surgical technique A vs B: then include both techniques in the intervention block).
- If the population is very broad (e.g. "adults"), leave the population block out instead of narrowing it.
- RCT filter to use exactly: {RCT_FILTER}
  Omit the filter only if the review explicitly includes non-randomized designs.
- No date or language limits. Valid embase.com syntax, balanced parentheses and quotes, AND/OR/NOT in capitals.
Answer ONLY with JSON: {{"blocks": {{"population": "...", "intervention": "...", "design": "..."}}, "query": "...", "notes": "..."}}"""


# ── Per-run API key (dashboard box) ───────────────────────────────────────────
# Keyed by the run's output_dir, which the search node gets from the graph state. Kept out of the graph state on
# purpose: that state is saved to the run database at the review gates.
_run_keys: Dict[str, str] = {}
_lock = threading.Lock()


def set_run_key(output_dir: str, api_key: Optional[str]) -> None:
    if output_dir and api_key and api_key.strip():
        with _lock:
            _run_keys[output_dir] = api_key.strip()


def clear_run_key(output_dir: str) -> None:
    with _lock:
        _run_keys.pop(output_dir, None)


def api_key_for(output_dir: Optional[str]) -> str:
    """The run's own key if one was given in the dashboard, else the server-wide EMBASE_API_KEY, else ""."""
    with _lock:
        return _run_keys.get(output_dir or "", "") or EMBASE_API_KEY


# ── API ───────────────────────────────────────────────────────────────────────

def _request(query: str, api_key: str, start: int = 1, count: int = PAGE_SIZE) -> dict:
    headers = {"X-ELS-APIKey": api_key, "Accept": "application/json"}
    if EMBASE_INSTTOKEN:
        headers["X-ELS-Insttoken"] = EMBASE_INSTTOKEN
    data = {"query": query, "start": str(start), "count": str(count), "sort": "relevance"}
    last = ""
    for attempt in range(5):
        try:
            # POST: Cochrane-style queries are often too long for a URL.
            r = requests.post(EMBASE_URL, headers=headers, data=data, timeout=90)
            time.sleep(_DELAY)
            if r.status_code in (401, 403):
                raise PermissionError(f"Embase API refused the key (HTTP {r.status_code}).")
            if r.status_code == 400:
                raise ValueError(f"Embase API rejected the query (HTTP 400): {r.text[:300]}")
            r.raise_for_status()
            return r.json()
        except (PermissionError, ValueError):
            raise
        except Exception as exc:  # network hiccup or 429 quota
            last = type(exc).__name__
            logger.debug(f"[Embase] request attempt {attempt + 1} failed: {last}")
            time.sleep(2 + 3 * attempt)
    raise RuntimeError(f"Embase API request failed ({last})")


def count_records(query: str, api_key: str) -> int:
    header = _request(query, api_key, start=1, count=1).get("header") or {}
    return int(header.get("hits") or 0)


def _text(value) -> str:
    """Embase JSON fields are strings, lists of strings, or lists of {"...text": "..."} objects."""
    if value is None:
        return ""
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return " ".join(t for t in (_text(v) for v in value) if t)
    if isinstance(value, dict):
        for k in ("ttltext", "para", "content", "$", "text"):
            if k in value:
                return _text(value[k])
    return ""


def parse_record(rec: dict) -> Optional[Dict]:
    head = rec.get("head") or {}
    ids = (rec.get("itemInfo") or {}).get("itemIdList") or {}
    source = rec.get("source") or {}
    title = _text((head.get("citationTitle") or {}).get("titleText")).strip()
    if not title:
        return None
    abstracts = (head.get("abstracts") or {}).get("abstracts") or []
    abstract = " ".join(_text(a.get("para") if isinstance(a, dict) else a) for a in abstracts).strip()
    authors = [" ".join(x for x in (a.get("surname"), a.get("initials")) if x)
               for a in ((rec.get("authorList") or {}).get("authors") or []) if isinstance(a, dict)]
    try:
        year = int(str(source.get("publicationYear") or "")[:4])
    except ValueError:
        year = 0
    doi = _text(ids.get("doi")).strip() or None
    pmid = _text(ids.get("medl")).strip() or None
    pui = _text(ids.get("pui")).strip() or _text(ids.get("embase")).strip()
    return {
        "id": f"embase:{pui}" if pui else (f"pubmed:{pmid}" if pmid else f"doi:{doi}" if doi else f"embase:{title[:40]}"),
        "title": title,
        "abstract": abstract,
        "authors": [a for a in authors if a],
        "year": year,
        "doi": doi,
        "pmid": pmid,
        "url": f"https://doi.org/{doi}" if doi else (f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else None),
        "source": SOURCE,
    }


def fetch_records(query: str, api_key: str, max_records: int = EMBASE_MAX_RECORDS) -> List[Dict]:
    """All records of the query in relevance order, 200 per request, up to max_records."""
    records: List[Dict] = []
    start, total = 1, None
    while len(records) < max_records and (total is None or start <= total):
        page = _request(query, api_key, start=start, count=min(PAGE_SIZE, max_records - len(records)))
        if total is None:
            total = int((page.get("header") or {}).get("hits") or 0)
        results = page.get("results") or []
        if not results:
            break
        records.extend(r for r in (parse_record(x) for x in results) if r)
        start += len(results)
    return records[:max_records]


# ── Query ─────────────────────────────────────────────────────────────────────

def build_query(plan: MetaAnalysisPlan, llm, api_key: str = "") -> Dict:
    """LLM writes the query. With an API key, Embase counts its records and the LLM gets one revision if the count is
    0 or above 50,000. Without a key the query is returned unchecked (for pasting into embase.com)."""
    protocol = {k: getattr(plan, k, None) for k in _PLAN_FIELDS}
    messages = [("system", SYSTEM_PROMPT),
                ("user", "REVIEW PROTOCOL (from our planning agent):\n" + json.dumps(protocol, indent=1, default=str))]
    out = _ask_json(llm, messages)
    query = out.get("query", "")
    count = count_records(query, api_key) if (query and api_key) else None
    first = {"query": query, "count": count}
    if count is not None and (count == 0 or count > 50000):
        feedback = (f"Embase feedback: the query returns {count} records. Revise the query (if 0 records it is too "
                    "narrow or broken; if more than 50000 it is too broad) and answer with the same JSON format.")
        messages += [("assistant", json.dumps(out)), ("user", feedback)]
        try:
            revised = _ask_json(llm, messages)
        except ValueError:
            revised = {}
        if revised.get("query"):
            out, query = revised, revised["query"]
            count = count_records(query, api_key)
    return {"query": query, "count": count, "blocks": out.get("blocks"), "notes": out.get("notes"),
            "first_attempt": first, "revised": first["query"] != query}


def embase_search(plan: MetaAnalysisPlan, llm, api_key: str) -> Tuple[List[Dict], Dict]:
    """Returns (raw paper dicts, query info). Never raises: a failure returns no records and the error."""
    try:
        info = build_query(plan, llm, api_key)
        records = fetch_records(info["query"], api_key) if info["query"] and info["count"] else []
        info["n_fetched"] = len(records)
        logger.info(f"[Embase] query returns {info['count']} records; fetched {len(records)}"
                    f"{' (revised after Embase feedback)' if info['revised'] else ''}.")
        return records, info
    except Exception as exc:
        logger.warning(f"[Embase] search failed: {exc}")
        return [], {"error": str(exc)}
