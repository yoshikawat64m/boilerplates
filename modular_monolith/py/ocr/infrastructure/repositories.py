from __future__ import annotations

from sqlalchemy.orm import Session

from ocr.core.models import OcrJob
from ocr.core.repositories import OcrJobRepository
from ocr.infrastructure.models import OcrJobRecord


class SqlAlchemyOcrJobRepository(OcrJobRepository):
    def __init__(self, session: Session) -> None:
        self._session = session

    def add(self, job: OcrJob) -> OcrJob:
        record = OcrJobRecord.from_domain(job)
        self._session.add(record)
        self._session.flush()
        return record.to_domain()

    def get(self, job_id: int) -> OcrJob | None:
        record = self._session.get(OcrJobRecord, job_id)
        if record is None:
            return None
        return record.to_domain()

    def save(self, job: OcrJob) -> None:
        if job.id is None:
            raise ValueError("cannot save OCR job without id")
        record = self._session.get(OcrJobRecord, job.id)
        if record is None:
            record = OcrJobRecord.from_domain(job)
            self._session.add(record)
        else:
            record.update_from_domain(job)
        self._session.flush()
