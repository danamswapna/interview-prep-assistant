from types import SimpleNamespace

from src.retriever import best_match


def fake_collection(distance):
    reply = {"metadatas": [[{"id": "x"}]], "distances": [[distance]]}
    return SimpleNamespace(query=lambda **kwargs: reply)


def test_close_match_is_used():
    assert best_match(fake_collection(0.6), "question") == {"id": "x"}


def test_unrelated_match_is_ignored():
    assert best_match(fake_collection(0.92), "question") is None