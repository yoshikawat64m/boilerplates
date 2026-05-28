from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum


class OcrJobStatus(StrEnum):
    QUEUED = "queued"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass(slots=True)
class OcrJob:
    id: int | None
    invoice_id: int
    original_filename: str
    status: OcrJobStatus
    raw_text: str | None = None
    error_message: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @classmethod
    def new(cls, *, invoice_id: int, original_filename: str) -> OcrJob:
        now = datetime.now(UTC)
        return cls(
            id=None,
            invoice_id=invoice_id,
            original_filename=original_filename,
            status=OcrJobStatus.QUEUED,
            created_at=now,
            updated_at=now,
        )

    def mark_processing(self) -> None:
        self.status = OcrJobStatus.PROCESSING
        self.updated_at = datetime.now(UTC)

    def mark_completed(self, *, raw_text: str) -> None:
        self.status = OcrJobStatus.COMPLETED
        self.raw_text = raw_text
        self.error_message = None
        self.updated_at = datetime.now(UTC)

    def mark_failed(self, *, error_message: str) -> None:
        self.status = OcrJobStatus.FAILED
        self.error_message = error_message
        self.updated_at = datetime.now(UTC)


@dataclass(frozen=True, slots=True)
class OcrResult:
    invoice_id: int
    raw_text: str
    vendor_name: str | None
    amount: Decimal | None
