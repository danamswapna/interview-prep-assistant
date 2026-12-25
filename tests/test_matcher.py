import json
from types import SimpleNamespace

import pytest

from src.matcher import MatchError, match_job

RESUME = "Skills: Python, SQL"
JOB = "We need Python and Power BI."


def fake_client(*rows):
    reply = json.dumps({"requirements": [
        {"skill": s, "job_quote": j, "resume_quote": r} for s, j, r in rows
    ]})
    create = lambda **kwargs: SimpleNamespace(output_text=reply)
    return SimpleNamespace(interactions=SimpleNamespace(create=create))


def test_invented_resume_evidence_is_not_a_match():
    client = fake_client(
        ("Python", "Python", "Skills: Python"),
        ("Power BI", "Power BI", "Built Power BI dashboards"),
        ("Java", "Java", ""),
    )
    matched, missing = match_job(RESUME, JOB, client)
    assert [m.skill for m in matched] == ["Python"]
    assert [m.skill for m in missing] == ["Power BI"]


def test_empty_job_description():
    with pytest.raises(MatchError, match="Paste"):
        match_job(RESUME, "  ")