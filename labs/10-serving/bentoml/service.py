"""BentoML kurulu ortamda kullanılacak servis yüzeyi."""


def predict(text: str) -> dict:
    priority = "urgent" if "kesildi" in text.casefold() else "medium"
    return {"priority": priority}
