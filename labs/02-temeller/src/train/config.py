"""Ortam değişkenlerinden okunan eğitim yapılandırması."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class TrainConfig(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TRAIN_", extra="ignore")

    data_path: str = "data/tickets.csv"
    test_size: float = Field(default=0.2, gt=0, lt=1)
    seed: int = 42
    mlflow_uri: str = "http://127.0.0.1:5000"
    experiment: str = "ticket-priority"

    def split_sizes(self, rows: int) -> tuple[int, int]:
        test_rows = max(1, int(rows * self.test_size))
        return rows - test_rows, test_rows
