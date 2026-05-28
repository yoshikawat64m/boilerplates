from __future__ import annotations

from sqlalchemy.orm import Session

from invoice.domain.models import Invoice
from invoice.domain.repositories import InvoiceRepository
from invoice.infrastructure.models import InvoiceRecord


class SqlAlchemyInvoiceRepository(InvoiceRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, invoice: Invoice) -> Invoice:
        record = InvoiceRecord.from_domain(invoice)
        self._session.add(record)
        self._session.flush()
        return record.to_domain()

    def get(self, invoice_id: int) -> Invoice | None:
        record = self._session.get(InvoiceRecord, invoice_id)
        if record is None:
            return None
        return record.to_domain()

    def save(self, invoice: Invoice) -> None:
        if invoice.id is None:
            raise ValueError("cannot save invoice without id")
        record = self._session.get(InvoiceRecord, invoice.id)
        if record is None:
            record = InvoiceRecord.from_domain(invoice)
            self._session.add(record)
        else:
            record.update_from_domain(invoice)
        self._session.flush()
