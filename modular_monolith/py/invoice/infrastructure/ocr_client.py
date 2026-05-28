from __future__ import annotations

from invoice.domain.ports import OcrRequestPort


class OcrModuleRequester(OcrRequestPort):
    def request_ocr(self, *, invoice_id: int, original_filename: str) -> int:
        from ocr.facade.internal import enqueue_ocr

        return enqueue_ocr(invoice_id=invoice_id, original_filename=original_filename)
