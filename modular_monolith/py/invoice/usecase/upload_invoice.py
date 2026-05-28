from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from invoice.domain.exceptions import InvoiceNotFoundError
from invoice.domain.models import Invoice, InvoiceStatus
from invoice.domain.ports import OcrRequestPort
from invoice.usecase.uow import InvoiceUnitOfWork


@dataclass(frozen=True, slots=True)
class UploadInvoiceCommand:
    original_filename: str


@dataclass(frozen=True, slots=True)
class UploadInvoiceResult:
    invoice_id: int
    ocr_job_id: int
    status: InvoiceStatus


class UploadInvoiceUseCase:
    def __init__(
        self,
        *,
        uow_factory: Callable[[], InvoiceUnitOfWork],
        ocr_requester: OcrRequestPort,
    ) -> None:
        self._uow_factory = uow_factory
        self._ocr_requester = ocr_requester

    def execute(self, command: UploadInvoiceCommand) -> UploadInvoiceResult:
        invoice = Invoice.new_upload(original_filename=command.original_filename)

        with self._uow_factory() as uow:
            saved = uow.invoices.add(invoice)
            if saved.id is None:
                raise RuntimeError("invoice id was not assigned")
            invoice_id = saved.id

        ocr_job_id = self._ocr_requester.request_ocr(
            invoice_id=invoice_id,
            original_filename=command.original_filename,
        )

        with self._uow_factory() as uow:
            saved = uow.invoices.get(invoice_id)
            if saved is None:
                raise InvoiceNotFoundError(invoice_id)
            saved.mark_ocr_queued(ocr_job_id=ocr_job_id)
            uow.invoices.save(saved)
            return UploadInvoiceResult(
                invoice_id=invoice_id,
                ocr_job_id=ocr_job_id,
                status=saved.status,
            )
