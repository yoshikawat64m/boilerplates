from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Enum, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from ocr.core.models import OcrJob, OcrJobStatus
from ocr.infrastructure.database import OcrBase


class OcrJobRecord(OcrBase):
    __tablename__ = "ocr_jobs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    invoice_id: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[OcrJobStatus] = mapped_column(
        Enum(OcrJobStatus, native_enum=False, length=32),
        nullable=False,
    )
    raw_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    @classmethod
    def from_domain(cls, job: OcrJob) -> OcrJobRecord:
        return cls(
            id=job.id,
            invoice_id=job.invoice_id,
            original_filename=job.original_filename,
            status=job.status,
            raw_text=job.raw_text,
            error_message=job.error_message,
            created_at=job.created_at,
            updated_at=job.updated_at,
        )

    def update_from_domain(self, job: OcrJob) -> None:
        self.invoice_id = job.invoice_id
        self.original_filename = job.original_filename
        self.status = job.status
        self.raw_text = job.raw_text
        self.error_message = job.error_message
        if job.created_at is not None:
            self.created_at = job.created_at
        if job.updated_at is not None:
            self.updated_at = job.updated_at

    def to_domain(self) -> OcrJob:
        return OcrJob(
            id=self.id,
            invoice_id=self.invoice_id,
            original_filename=self.original_filename,
            status=self.status,
            raw_text=self.raw_text,
            error_message=self.error_message,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
