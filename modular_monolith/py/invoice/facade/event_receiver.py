from __future__ import annotations

from decimal import Decimal

from invoice.infrastructure.uow import SqlAlchemyInvoiceUnitOfWork
from invoice.usecase.apply_ocr_result import ApplyOcrResultCommand, ApplyOcrResultUseCase


def handle_ocr_completed(
    *,
    invoice_id: int,
    raw_text: str,
    vendor_name: str | None,
    amount: Decimal | None,
) -> None:
    usecase = ApplyOcrResultUseCase(uow_factory=SqlAlchemyInvoiceUnitOfWork)
    usecase.execute(
        ApplyOcrResultCommand(
            invoice_id=invoice_id,
            raw_text=raw_text,
            vendor_name=vendor_name,
            amount=amount,
        )
    )
