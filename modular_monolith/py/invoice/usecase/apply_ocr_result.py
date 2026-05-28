from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from decimal import Decimal

from invoice.domain.exceptions import InvoiceNotFoundError
from invoice.usecase.uow import InvoiceUnitOfWork


@dataclass(frozen=True, slots=True)
class ApplyOcrResultCommand:
    invoice_id: int
    raw_text: str
    vendor_name: str | None
    amount: Decimal | None


class ApplyOcrResultUseCase:
    def __init__(self, *, uow_factory: Callable[[], InvoiceUnitOfWork]) -> None:
        self._uow_factory = uow_factory

    def execute(self, command: ApplyOcrResultCommand) -> None:
        with self._uow_factory() as uow:
            invoice = uow.invoices.get(command.invoice_id)
            if invoice is None:
                raise InvoiceNotFoundError(command.invoice_id)
            invoice.apply_ocr_result(
                ocr_text=command.raw_text,
                vendor_name=command.vendor_name,
                amount=command.amount,
            )
            uow.invoices.save(invoice)
