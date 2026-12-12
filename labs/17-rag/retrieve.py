"""Küçük kelime kesişimi ile geri getirme. Vektör veritabanı lab notunda anlatılır."""


def retrieve(query: str, documents: list[str], k: int = 2) -> list[str]:
    tokens = set(query.casefold().split())
    ranked = sorted(documents, key=lambda doc: len(tokens & set(doc.casefold().split())), reverse=True)
    return ranked[:k]
