"""Harici kütüphane olmadan çalışan kural tabanlı öncelik modeli."""

URGENT = ("kesildi", "500", "giremiyor", "down")
HIGH = ("fatura", "ödeme", "charged", "iptal")


def predict_priority(text: str) -> str:
    lowered = text.casefold()
    if any(token in lowered for token in URGENT):
        return "urgent"
    if any(token in lowered for token in HIGH):
        return "high"
    if "?" in text:
        return "low"
    return "medium"


def accuracy(pairs: list[tuple[str, str]]) -> float:
    if not pairs:
        return 0.0
    hits = sum(predict_priority(text) == label for text, label in pairs)
    return hits / len(pairs)
