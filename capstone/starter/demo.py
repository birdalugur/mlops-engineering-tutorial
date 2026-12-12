"""Destek talebi platformunun çalışan iskeleti."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[2] / "labs" / "17-rag"))
from retrieve import retrieve  # noqa: E402

KB = [
    "Fatura iadesi finans ekibine düşer ve üç iş günü sürer.",
    "API anahtarı hesap ayarları sayfasından üretilir.",
    "500 hatası olay kaydı açar ve öncelik acildir.",
]


def priority(text: str) -> str:
    lowered = text.casefold()
    if "500" in lowered or "kesildi" in lowered:
        return "urgent"
    if "fatura" in lowered or "ödeme" in lowered:
        return "high"
    return "medium"


def answer(question: str) -> dict:
    hits = retrieve(question, KB, k=1)
    return {"priority": priority(question), "context": hits[0] if hits else ""}


if __name__ == "__main__":
    print(answer("Üretimde 500 hatası var"))
