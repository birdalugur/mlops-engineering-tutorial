"""Airflow 3 TaskFlow örneği. Ortam kurulmadan sözdizimi doğrulanır."""

from datetime import datetime

try:
    from airflow.sdk import dag, task
except ImportError:  # pragma: no cover - yerel sözdizimi denetiminde Airflow yoktur
    def dag(**_kwargs):
        def wrap(fn):
            return fn
        return wrap

    def task(fn):
        return fn


@dag(schedule="@daily", start_date=datetime(2026, 1, 1), catchup=False, tags=["mlops"])
def ticket_train():
    @task
    def validate() -> str:
        return "ok"

    @task
    def train(status: str) -> str:
        if status != "ok":
            raise RuntimeError("kalite kapısı kapalı")
        return "model-candidate"

    train(validate())


ticket_train()
