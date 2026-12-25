import json
from types import SimpleNamespace

import pytest

from src.analyzer import Resume
from src.feedback import FeedbackError, evaluate_answer

RESUME = Resume(skills=[], projects=[], experience=[])


def fake_client(reply=None, error=None):
    def create(**kwargs):
        if error:
            raise error
        return SimpleNamespace(output_text=reply)

    return SimpleNamespace(interactions=SimpleNamespace(create=create))

def test_praise_that_contradicts_the_answer_is_removed():
    reply = json.dumps({
        "verdict": "Partly correct",
        "topic": "Lists",
        "correct": [
            {"point": "Lists can change", "quote": "a list can be changed"},
            {"point": "Mentioned speed", "quote": "tuples are faster"},
        ],
        "missing": [],
        "improved_answer": "...",
    })
    feedback = evaluate_answer("List vs tuple?", "A list can be changed.", RESUME, fake_client(reply))
    assert [p.point for p in feedback.correct] == ["Lists can change"]

    feedback = evaluate_answer("List vs tuple?", "A list can be changed.", RESUME, fake_client(reply))
    assert [p.point for p in feedback.correct] == ["Lists can change"]


def test_empty_answer():
    with pytest.raises(FeedbackError, match="Type an answer"):
        evaluate_answer("List vs tuple?", "   ", RESUME)


@pytest.mark.parametrize("client", [fake_client(error=TimeoutError()), fake_client("not json")])
def test_api_problems(client):
    with pytest.raises(FeedbackError, match="Could not get feedback"):
        evaluate_answer("List vs tuple?", "A list can be changed.", RESUME, client)