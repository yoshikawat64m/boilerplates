from __future__ import annotations

from typing import Protocol


class OcrRequestPort(Protocol):
    def request_ocr(self, *, invoice_id: int, original_filename: str) -> int:
        """Returns the OCR module job id."""
