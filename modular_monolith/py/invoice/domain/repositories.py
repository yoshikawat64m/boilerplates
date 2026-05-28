from __future__ import annotations

from typing import Protocol

from invoice.domain.models import Invoice


class InvoiceRepository(Protocol):
    def add(self, invoice: Invoice) -> Invoice:
        raise NotImplementedError

    def get(self, invoice_id: int) -> Invoice | None:
        raise NotImplementedError

    def save(self, invoice: Invoice) -> None:
        raise NotImplementedError
