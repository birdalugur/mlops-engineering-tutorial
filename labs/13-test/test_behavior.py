import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "10-serving" / "fastapi"))
from app import score  # noqa: E402


def test_invoice_is_high() -> None:
    assert score("Fatura iki kez çekildi") == "high"


def test_empty_channel_words_stay_medium() -> None:
    assert score("Rapor tarihi yanlış") == "medium"
