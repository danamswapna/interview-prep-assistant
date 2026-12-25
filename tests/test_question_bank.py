from src.question_bank import load_bank

FIELDS = {"id", "topic", "question", "explanation", "source"}


def test_every_entry_is_complete():
    for entry in load_bank():
        assert set(entry) == FIELDS
        assert all(value.strip() for value in entry.values())
        assert entry["source"].startswith("https://")


def test_ids_are_unique():
    ids = [entry["id"] for entry in load_bank()]
    assert len(ids) == len(set(ids))