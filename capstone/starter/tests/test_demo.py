import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from demo import answer  # noqa: E402


def test_outage_is_urgent() -> None:
    result = answer("Üretimde 500 hatası var")
    assert result["priority"] == "urgent"
    assert "olay" in result["context"]
