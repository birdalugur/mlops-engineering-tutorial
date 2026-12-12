from pathlib import Path

from agent import Agent
from demo import answer
from drift import psi
from service import explain
from features import feature_vector
from assets import gate
from retrieve import retrieve
from scaffold import scaffold
from sign_notes import digest


def test_psi_zero_when_same() -> None:
    assert abs(psi([10, 10, 10], [10, 10, 10])) < 1e-9


def test_agent_blocks_unknown_tool() -> None:
    bot = Agent()
    try:
        bot.call("delete")
    except PermissionError:
        return
    raise AssertionError("izinsiz araç geçti")


def test_retrieve_prefers_overlap() -> None:
    docs = ["fatura iadesi üç gün", "ekran rengi mavi"]
    assert "fatura" in retrieve("fatura nerede", docs, k=1)[0]


def test_scaffold_writes_name(tmp_path: Path) -> None:
    scaffold(tmp_path / "proj", "ticket")
    assert 'name = "ticket"' in (tmp_path / "proj" / "pyproject.toml").read_text()


def test_digest_stable(tmp_path: Path) -> None:
    target = tmp_path / "model.bin"
    target.write_bytes(b"abc")
    assert digest(target) == digest(target)


def test_explain_payment() -> None:
    assert explain("ödeme alınmadı")["priority"] == "high"


def test_feature_vector_known_channel() -> None:
    assert feature_vector("email", "iki kelime")["channel_code"] == 0.0


def test_gate_rejects_low_metric() -> None:
    try:
        gate(0.1, threshold=0.5)
    except RuntimeError:
        return
    raise AssertionError("düşük metrik geçti")


def test_answer_uses_context() -> None:
    assert answer("API anahtarı")["context"]
