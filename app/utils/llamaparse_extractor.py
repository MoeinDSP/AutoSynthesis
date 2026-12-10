"""
LlamaParse extractor — converts a PDF to structured markdown via the
LlamaIndex Cloud REST API (no SDK dependency).

API flow (v2 Parse API -- new LlamaCloud accounts no longer have v1, they get "410 Gone"):
  1. POST /api/v2/parse/upload (multipart: file + configuration JSON) → job id
  2. Poll GET /api/v2/parse/{id}?expand=markdown_full → job.status in {PENDING, RUNNING, COMPLETED, FAILED, CANCELLED};
     the whole-document markdown is the response's "markdown_full" string.
Older accounts that still only have the v1 API fall back to it:
  POST /api/parsing/upload → poll GET /api/parsing/job/{id} → GET /api/parsing/job/{id}/result/markdown

Usage:
    from utils.llamaparse_extractor import extract_text_llamaparse, extract_text_llamaparse_from_bytes
"""

import logging
import os
import tempfile
import time

logger = logging.getLogger(__name__)

_BASE_URL = "https://api.cloud.llamaindex.ai"
_UPLOAD_PATH = "/api/parsing/upload"
_JOB_PATH = "/api/parsing/job/{job_id}"
_RESULT_PATH = "/api/parsing/job/{job_id}/result/markdown"

_V2_UPLOAD_PATH = "/api/v2/parse/upload"
_V2_JOB_PATH = "/api/v2/parse/{job_id}"
# cost_effective = the standard (non-premium) parse, as the v1 call used ("premium_mode": "false")
_V2_CONFIGURATION = {"tier": "cost_effective", "version": "latest"}

_POLL_INTERVAL = 3   # seconds between status checks
_POLL_TIMEOUT  = 120 # seconds before giving up


def _post_upload(pdf_bytes: bytes, api_key: str) -> str:
    """Upload PDF bytes and return the job_id."""
    import requests
    headers = {"Authorization": f"Bearer {api_key}"}
    files = {"file": ("paper.pdf", pdf_bytes, "application/pdf")}
    data = {"result_type": "markdown", "premium_mode": "false"}
    resp = requests.post(
        _BASE_URL + _UPLOAD_PATH,
        headers=headers,
        files=files,
        data=data,
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()["id"]


def _poll_job(job_id: str, api_key: str) -> str:
    """Poll until job is SUCCESS, then return the markdown result."""
    import requests
    headers = {"Authorization": f"Bearer {api_key}"}
    status_url = _BASE_URL + _JOB_PATH.format(job_id=job_id)
    result_url = _BASE_URL + _RESULT_PATH.format(job_id=job_id)

    deadline = time.monotonic() + _POLL_TIMEOUT
    while time.monotonic() < deadline:
        resp = requests.get(status_url, headers=headers, timeout=30)
        resp.raise_for_status()
        status = resp.json().get("status", "")

        if status == "SUCCESS":
            r = requests.get(result_url, headers=headers, timeout=60)
            r.raise_for_status()
            return r.json().get("markdown", "")

        if status == "ERROR":
            raise RuntimeError(f"LlamaParse job {job_id} failed: {resp.json()}")

        logger.debug(f"[LlamaParse] job {job_id} status={status}, waiting…")
        time.sleep(_POLL_INTERVAL)

    raise TimeoutError(f"LlamaParse job {job_id} timed out after {_POLL_TIMEOUT}s")


def _parse_v2(pdf_bytes: bytes, api_key: str) -> str:
    """v2 Parse API: upload, poll, return the whole-document markdown."""
    import json
    import requests
    headers = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(
        _BASE_URL + _V2_UPLOAD_PATH, headers=headers,
        files={"file": ("paper.pdf", pdf_bytes, "application/pdf")},
        data={"configuration": json.dumps(_V2_CONFIGURATION)}, timeout=60,
    )
    resp.raise_for_status()
    job_id = resp.json()["id"]
    logger.info(f"[LlamaParse] Job submitted (v2): {job_id}")
    deadline = time.monotonic() + _POLL_TIMEOUT
    while time.monotonic() < deadline:
        r = requests.get(_BASE_URL + _V2_JOB_PATH.format(job_id=job_id), headers=headers,
                         params={"expand": "markdown_full"}, timeout=60)
        r.raise_for_status()
        body = r.json()
        status = (body.get("job") or {}).get("status") or body.get("status", "")
        if status == "COMPLETED":
            return body.get("markdown_full") or ""
        if status in ("FAILED", "CANCELLED"):
            raise RuntimeError(f"LlamaParse v2 job {job_id} {status}: {(body.get('job') or {}).get('error_message')}")
        time.sleep(_POLL_INTERVAL)
    raise TimeoutError(f"LlamaParse v2 job {job_id} timed out after {_POLL_TIMEOUT}s")


def extract_text_llamaparse_from_bytes(pdf_bytes: bytes, api_key: str) -> str:
    """
    Extract structured markdown from raw PDF bytes via the LlamaParse REST API.

    Returns full-document markdown. Returns empty string on failure.
    """
    if not api_key:
        logger.error("[LlamaParse] No LlamaCloud API key provided.")
        return ""

    import requests
    try:
        markdown = _parse_v2(pdf_bytes, api_key)
        logger.info(f"[LlamaParse] Extracted {len(markdown):,} chars (v2)")
        return markdown
    except requests.HTTPError as exc:
        code = exc.response.status_code if exc.response is not None else None
        if code not in (404, 405, 410):   # v2 not available for this account: try the v1 API below
            logger.error(f"[LlamaParse] API call failed: {exc}")
            return ""
    except Exception as exc:
        logger.error(f"[LlamaParse] API call failed: {exc}")
        return ""
    try:
        job_id = _post_upload(pdf_bytes, api_key)
        logger.info(f"[LlamaParse] Job submitted (v1): {job_id}")
        markdown = _poll_job(job_id, api_key)
        logger.info(f"[LlamaParse] Extracted {len(markdown):,} chars (job {job_id})")
        return markdown
    except Exception as exc:
        logger.error(f"[LlamaParse] API call failed: {exc}")
        return ""


def extract_text_llamaparse(pdf_path: str, api_key: str) -> str:
    """
    Extract structured markdown from a PDF file via the LlamaParse REST API.

    Returns full-document markdown. Returns empty string on failure.
    """
    try:
        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()
    except OSError as exc:
        logger.error(f"[LlamaParse] Cannot read file {pdf_path}: {exc}")
        return ""

    return extract_text_llamaparse_from_bytes(pdf_bytes, api_key)
