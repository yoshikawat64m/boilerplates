from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from decimal import Decimal

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from invoice.domain.exceptions import InvoiceNotFoundError
from invoice.facade.api import get_invoice, upload_invoice
from invoice.infrastructure.database import create_invoice_tables
from ocr.infrastructure.database import create_ocr_tables
from shared.config import get_settings


class UploadInvoiceResponse(BaseModel):
    invoice_id: int
    ocr_job_id: int
    status: str


class InvoiceResponse(BaseModel):
    id: int
    original_filename: str
    status: str
    ocr_job_id: int | None
    ocr_text: str | None
    vendor_name: str | None
    amount: Decimal | None


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    settings = get_settings()
    if settings.auto_create_tables:
        create_invoice_tables()
        create_ocr_tables()
    yield


app = FastAPI(title="Modular Monolith Boilerplate", lifespan=lifespan)


@app.post("/invoices", response_model=UploadInvoiceResponse, status_code=202)
async def post_invoice(file: UploadFile = File(...)) -> UploadInvoiceResponse:
    # The sample does not persist binary files. Add object storage in invoice.infrastructure.
    await file.read()
    result = upload_invoice(original_filename=file.filename or "uploaded-invoice")
    return UploadInvoiceResponse(
        invoice_id=result.invoice_id,
        ocr_job_id=result.ocr_job_id,
        status=result.status.value,
    )


@app.get("/invoices/{invoice_id}", response_model=InvoiceResponse)
def get_invoice_endpoint(invoice_id: int) -> InvoiceResponse:
    try:
        invoice = get_invoice(invoice_id)
    except InvoiceNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    return InvoiceResponse(
        id=invoice.id or invoice_id,
        original_filename=invoice.original_filename,
        status=invoice.status.value,
        ocr_job_id=invoice.ocr_job_id,
        ocr_text=invoice.ocr_text,
        vendor_name=invoice.vendor_name,
        amount=invoice.amount,
    )
