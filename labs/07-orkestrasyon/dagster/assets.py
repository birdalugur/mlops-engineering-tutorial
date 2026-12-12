"""Dagster yüklü değilken de içe aktarılabilen varlık taslağı."""


def clean_tickets(rows: list[dict]) -> list[dict]:
    return [row for row in rows if row.get("text")]


def gate(metric: float, threshold: float = 0.5) -> str:
    if metric < threshold:
        raise RuntimeError(f"metrik {metric} eşiğin altında")
    return "champion-aday"
