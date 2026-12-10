"""utils/llamaparse_extractor.py: v2 Parse API first (new accounts get 410 on v1), v1 as fallback. No network."""
from types import SimpleNamespace
from unittest.mock import patch

import requests

import utils.llamaparse_extractor as lp


def _resp(status, body):
    r = SimpleNamespace(status_code=status, json=lambda: body)
    def raise_for_status():
        if status >= 400:
            raise requests.HTTPError(response=r)
    r.raise_for_status = raise_for_status
    return r


def test_v2_flow_returns_markdown_full():
    with patch.object(requests, "post", return_value=_resp(200, {"id": "pjb-1", "status": "PENDING"})), \
         patch.object(requests, "get", side_effect=[_resp(200, {"job": {"status": "RUNNING"}}),
                                                    _resp(200, {"job": {"status": "COMPLETED"}, "markdown_full": "# Paper"})]), \
         patch.object(lp.time, "sleep"):
        assert lp.extract_text_llamaparse_from_bytes(b"%PDF-", "k") == "# Paper"


def test_falls_back_to_v1_when_v2_is_not_available():
    posts = [_resp(410, {"detail": "gone"}), _resp(200, {"id": "job-1"})]
    gets = [_resp(200, {"status": "SUCCESS"}), _resp(200, {"markdown": "# Old API"})]
    with patch.object(requests, "post", side_effect=posts), patch.object(requests, "get", side_effect=gets), \
         patch.object(lp.time, "sleep"):
        assert lp.extract_text_llamaparse_from_bytes(b"%PDF-", "k") == "# Old API"


def test_failed_job_returns_empty_string():
    with patch.object(requests, "post", return_value=_resp(200, {"id": "pjb-1"})), \
         patch.object(requests, "get", return_value=_resp(200, {"job": {"status": "FAILED", "error_message": "x"}})), \
         patch.object(lp.time, "sleep"):
        assert lp.extract_text_llamaparse_from_bytes(b"%PDF-", "k") == ""
