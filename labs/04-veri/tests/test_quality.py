from datetime import datetime, timezone

from quality import validate_rows


def test_valid_row() -> None:
    row = {
        "ticket_id": "T-1",
        "created_at": datetime.now(timezone.utc),
        "channel": "email",
        "language": "tr",
        "text": "Fatura iki kez çekildi",
        "priority": "high",
        "resolution_hours": 6,
    }
    assert validate_rows([row]) == []


def test_bad_channel_fails() -> None:
    row = {
        "ticket_id": "T-1",
        "created_at": datetime.now(timezone.utc),
        "channel": "fax",
        "language": "tr",
        "text": "deneme metni",
        "priority": "low",
        "resolution_hours": 1,
    }
    assert validate_rows([row])
