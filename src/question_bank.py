import json
from pathlib import Path

BANK_PATH = Path(__file__).parent.parent / "data" / "question_bank.json"


def load_bank(path=BANK_PATH):
    return json.loads(Path(path).read_text(encoding="utf-8"))