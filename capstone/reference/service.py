"""Açıklama üreten referans skorlayıcı."""


def explain(text: str) -> dict:
    lowered = text.casefold()
    if "500" in lowered or "kesildi" in lowered:
        return {"priority": "urgent", "reason": "kesinti sözcüğü"}
    if "fatura" in lowered or "ödeme" in lowered:
        return {"priority": "high", "reason": "ödeme sözcüğü"}
    return {"priority": "medium", "reason": "varsayılan"}
