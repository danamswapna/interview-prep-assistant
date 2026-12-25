from src.feedback import Feedback, Point
from src.report import build_report


def graded(verdict, topic, correct=(), missing=()):
    return "answer", Feedback(
        verdict=verdict,
        topic=topic,
        correct=[Point(point=p, quote=p) for p in correct],
        missing=list(missing),
        improved_answer="",
    )


def test_report_summarises_answers():
    report = build_report(5, {
        0: graded("Correct", "Lists", correct=["Knows mutability"]),
        1: graded("Incorrect", "Dictionaries", missing=["Swap the pair"]),
    })
    assert report["answered"] == 2
    assert report["score"] == 50
    assert report["strengths"] == ["Lists: Knows mutability"]
    assert report["improve"] == ["Dictionaries: Swap the pair"]
    assert report["revise"] == ["Dictionaries"]


def test_report_with_no_answers():
    report = build_report(5, {})
    assert report["score"] is None
    assert report["revise"] == []