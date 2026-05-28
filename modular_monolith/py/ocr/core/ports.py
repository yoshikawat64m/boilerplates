from __future__ import annotations

from typing import Protocol

from ocr.core.models import OcrJob, OcrResult


class OcrEngine(Protocol):
    def extract(self, job: OcrJob) -> OcrResult:
        raise NotImplementedError


class InvoiceResultDispatcher(Protocol):
    """Port defined by the OCR module for dispatching OCR results to its parent."""

    def dispatch(self, result: OcrResult) -> None:
        raise NotImplementedError


class OcrTaskQueue(Protocol):
    def enqueue(self, *, job_id: int) -> None:
        raise NotImplementedError
