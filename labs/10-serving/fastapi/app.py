"""Öncelik servisi. Üretimde model artefaktı bu fonksiyonun yerine geçer."""

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    channel: str = "email"


class PredictResponse(BaseModel):
    priority: str
    model_version: str = "baseline-0"


def score(text: str) -> str:
    lowered = text.casefold()
    if "500" in lowered or "kesildi" in lowered:
        return "urgent"
    if "fatura" in lowered or "ödeme" in lowered:
        return "high"
    return "medium"


def create_app():
    from fastapi import FastAPI

    app = FastAPI(title="ticket-priority", version="0.1.0")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.post("/predict", response_model=PredictResponse)
    def predict(body: PredictRequest) -> PredictResponse:
        return PredictResponse(priority=score(body.text))

    return app
