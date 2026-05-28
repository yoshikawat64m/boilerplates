from __future__ import annotations

from typing import Protocol

from ocr.core.models import OcrJob


class OcrJobRepository(Protocol):
    def add(self, job: OcrJob) -> OcrJob:
        raise NotImplementedError

    def get(self, job_id: int) -> OcrJob | None:
        raise NotImplementedError

    def save(self, job: OcrJob) -> None:
        raise NotImplementedError
