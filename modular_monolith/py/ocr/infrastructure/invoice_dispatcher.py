from __future__ import annotations

from ocr.core.models import OcrResult
from ocr.core.ports import InvoiceResultDispatcher


class InvoiceFacadeResultDispatcher(InvoiceResultDispatcher):
    def dispatch(self, result: OcrResult) -> None:
        from invoice.facade.event_receiver import handle_ocr_completed

        handle_ocr_completed(
            invoice_id=result.invoice_id,
            raw_text=result.raw_text,
            vendor_name=result.vendor_name,
            amount=result.amount,
        )
