from types import SimpleNamespace

import pytest

from src.analyzer import Resume
from src.questions import QuestionError, generate_questions

RESUME = Resume(skills=[], projects=[], experience=[])


def fake_client(reply):
    sent = {}

    def create(**kwargs):
        sent.update(kwargs)
        return SimpleNamespace(output_text=reply)

    return SimpleNamespace(interactions=SimpleNamespace(create=create)), sent



def test_role_and_difficulty_reach_the_ai():
    client, sent = fake_client('{"questions": [{"category": "HR", "question": "Why us?"}]}')
    questions = generate_questions(RESUME, "Data Analyst", "Hard", client=client)
    assert questions[0].question == "Why us?"
    assert "Role: Data Analyst" in sent["input"]
    assert "Difficulty: Hard" in sent["input"]


@pytest.mark.parametrize("reply", ['{"questions": []}', "not json"])
def test_bad_reply_gives_clear_error(reply):
    client, _ = fake_client(reply)
    with pytest.raises(QuestionError):
        generate_questions(RESUME, "Data Analyst", "Easy", client=client)


def test_earlier_questions_are_sent_to_the_ai():
    client, sent = fake_client('{"questions": [{"category": "HR", "question": "Why us?"}]}')
    generate_questions(RESUME, "Data Analyst", "Easy", client=client, avoid=["What is a tuple?"])
    assert "What is a tuple?" in sent["input"]