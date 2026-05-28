from __future__ import annotations

from decimal import Decimal

from ocr.core.models import OcrJob, OcrResult
from ocr.core.ports import OcrEngine


class MockOcrEngine(OcrEngine):
    def extract(self, job: OcrJob) -> OcrResult:
        raw_text = (
            f"Invoice OCR result\n"
            f"source={job.original_filename}\n"
            "vendor=Sample Vendor\n"
            "amount=12345.00"
        )
        return OcrResult(
            invoice_id=job.invoice_id,
            raw_text=raw_text,
            vendor_name="Sample Vendor",
            amount=Decimal("12345.00"),
        )
