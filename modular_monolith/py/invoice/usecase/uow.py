from __future__ import annotations

from types import TracebackType
from typing import Protocol

from invoice.domain.repositories import InvoiceRepository


class InvoiceUnitOfWork(Protocol):
    invoices: InvoiceRepository

    def __enter__(self) -> InvoiceUnitOfWork:
        raise NotImplementedError

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        raise NotImplementedError
