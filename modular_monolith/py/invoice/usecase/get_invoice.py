from __future__ import annotations

from collections.abc import Callable

from invoice.domain.exceptions import InvoiceNotFoundError
from invoice.domain.models import Invoice
from invoice.usecase.uow import InvoiceUnitOfWork


class GetInvoiceUseCase:
    def __init__(self, *, uow_factory: Callable[[], InvoiceUnitOfWork]) -> None:
        self._uow_factory = uow_factory

    def execute(self, invoice_id: int) -> Invoice:
        with self._uow_factory() as uow:
            invoice = uow.invoices.get(invoice_id)
            if invoice is None:
                raise InvoiceNotFoundError(invoice_id)
            return invoice
