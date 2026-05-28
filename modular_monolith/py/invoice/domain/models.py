from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from decimal import Decimal
from enum import StrEnum


class InvoiceStatus(StrEnum):
    UPLOADED = "uploaded"
    OCR_QUEUED = "ocr_queued"
    OCR_COMPLETED = "ocr_completed"
    OCR_FAILED = "ocr_failed"


@dataclass(slots=True)
class Invoice:
    id: int | None
    original_filename: str
    status: InvoiceStatus
    ocr_job_id: int | None = None
    ocr_text: str | None = None
    vendor_name: str | None = None
    amount: Decimal | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    @classmethod
    def new_upload(cls, *, original_filename: str) -> Invoice:
        now = datetime.now(UTC)
        return cls(
            id=None,
            original_filename=original_filename,
            status=InvoiceStatus.UPLOADED,
            created_at=now,
            updated_at=now,
        )

    def mark_ocr_queued(self, *, ocr_job_id: int) -> None:
        self.ocr_job_id = ocr_job_id
        self.status = InvoiceStatus.OCR_QUEUED
        self.updated_at = datetime.now(UTC)

    def apply_ocr_result(
        self,
        *,
        ocr_text: str,
        vendor_name: str | None,
        amount: Decimal | None,
    ) -> None:
        self.ocr_text = ocr_text
        self.vendor_name = vendor_name
        self.amount = amount
        self.status = InvoiceStatus.OCR_COMPLETED
        self.updated_at = datetime.now(UTC)

    def mark_ocr_failed(self) -> None:
        self.status = InvoiceStatus.OCR_FAILED
        self.updated_at = datetime.now(UTC)
