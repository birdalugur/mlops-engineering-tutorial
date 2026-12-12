"""Destek talebi satırı için küçük veri sözleşmesi."""

from datetime import datetime
from pydantic import BaseModel, Field, ValidationError


class Ticket(BaseModel):
    ticket_id: str = Field(pattern=r"^T-\d+$")
    created_at: datetime
    channel: str = Field(pattern=r"^(email|chat|web|phone)$")
    language: str = Field(pattern=r"^(tr|en)$")
    text: str = Field(min_length=3, max_length=2000)
    priority: str = Field(pattern=r"^(low|medium|high|urgent)$")
    resolution_hours: float = Field(ge=0, le=240)


def validate_rows(rows: list[dict]) -> list[str]:
    errors: list[str] = []
    for index, row in enumerate(rows):
        try:
            Ticket.model_validate(row)
        except ValidationError as exc:
            errors.append(f"satır {index}: {exc.error_count()} hata")
    return errors
