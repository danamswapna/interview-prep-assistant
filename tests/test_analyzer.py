import json
from types import SimpleNamespace

import pytest

from src.analyzer import AnalysisError, analyze_resume, unsupported_skills

RESUME = "Skills: Python, SQL"


def fake_client(reply=None, error=None):
    def create(**kwargs):
        if error:
            raise error
        return SimpleNamespace(output_text=reply)

    return SimpleNamespace(interactions=SimpleNamespace(create=create))


def reply_with(*skills):
    return json.dumps({
        "skills": [{"name": n, "evidence": e} for n, e in skills],
        "projects": [],
        "experience": [],
    })


def test_invented_skill_is_flagged():
    reply = reply_with(("Python", RESUME), ("Java", "Skills: Java"))
    resume = analyze_resume(RESUME, fake_client(reply))
    assert unsupported_skills(resume, RESUME) == ["Java"]


def test_duplicate_skills_are_removed():
    reply = reply_with(("Python", RESUME), ("python", RESUME))
    resume = analyze_resume(RESUME, fake_client(reply))
    assert len(resume.skills) == 1


def test_api_timeout():
    with pytest.raises(AnalysisError):
        analyze_resume(RESUME, fake_client(error=TimeoutError()))


def test_reply_that_is_not_json():
    with pytest.raises(AnalysisError):
        analyze_resume(RESUME, fake_client("sorry, I cannot help"))