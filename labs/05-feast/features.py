"""Eğitim ve servisin paylaştığı özellik fonksiyonları."""


def channel_code(channel: str) -> int:
    return {"email": 0, "chat": 1, "web": 2, "phone": 3}.get(channel, -1)


def text_length(text: str) -> int:
    return len(text.split())


def feature_vector(channel: str, text: str) -> dict[str, float]:
    return {"channel_code": float(channel_code(channel)), "text_tokens": float(text_length(text))}
