from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, Enum, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from invoice.domain.models import Invoice, InvoiceStatus
from invoice.infrastructure.database import InvoiceBase


class InvoiceRecord(InvoiceBase):
    __tablename__ = "invoices"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    original_filename: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[InvoiceStatus] = mapped_column(
        Enum(InvoiceStatus, native_enum=False, length=32),
        nullable=False,
    )
    ocr_job_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    ocr_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    vendor_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    amount: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    @classmethod
    def from_domain(cls, invoice: Invoice) -> InvoiceRecord:
        return cls(
            id=invoice.id,
            original_filename=invoice.original_filename,
            status=invoice.status,
            ocr_job_id=invoice.ocr_job_id,
            ocr_text=invoice.ocr_text,
            vendor_name=invoice.vendor_name,
            amount=invoice.amount,
            created_at=invoice.created_at,
            updated_at=invoice.updated_at,
        )

    def update_from_domain(self, invoice: Invoice) -> None:
        self.original_filename = invoice.original_filename
        self.status = invoice.status
        self.ocr_job_id = invoice.ocr_job_id
        self.ocr_text = invoice.ocr_text
        self.vendor_name = invoice.vendor_name
        self.amount = invoice.amount
        if invoice.created_at is not None:
            self.created_at = invoice.created_at
        if invoice.updated_at is not None:
            self.updated_at = invoice.updated_at

    def to_domain(self) -> Invoice:
        return Invoice(
            id=self.id,
            original_filename=self.original_filename,
            status=self.status,
            ocr_job_id=self.ocr_job_id,
            ocr_text=self.ocr_text,
            vendor_name=self.vendor_name,
            amount=self.amount,
            created_at=self.created_at,
            updated_at=self.updated_at,
        )
