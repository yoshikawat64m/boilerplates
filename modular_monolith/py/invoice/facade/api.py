from __future__ import annotations

from invoice.domain.models import Invoice
from invoice.infrastructure.ocr_client import OcrModuleRequester
from invoice.infrastructure.uow import SqlAlchemyInvoiceUnitOfWork
from invoice.usecase.get_invoice import GetInvoiceUseCase
from invoice.usecase.upload_invoice import (
    UploadInvoiceCommand,
    UploadInvoiceResult,
    UploadInvoiceUseCase,
)


def upload_invoice(*, original_filename: str) -> UploadInvoiceResult:
    usecase = UploadInvoiceUseCase(
        uow_factory=SqlAlchemyInvoiceUnitOfWork,
        ocr_requester=OcrModuleRequester(),
    )
    return usecase.execute(UploadInvoiceCommand(original_filename=original_filename))


def get_invoice(invoice_id: int) -> Invoice:
    usecase = GetInvoiceUseCase(uow_factory=SqlAlchemyInvoiceUnitOfWork)
    return usecase.execute(invoice_id)
