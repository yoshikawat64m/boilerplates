from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from ocr.core.exceptions import OcrJobNotFoundError
from ocr.core.ports import InvoiceResultDispatcher, OcrEngine
from ocr.usecase.uow import OcrUnitOfWork


@dataclass(frozen=True, slots=True)
class RunOcrResult:
    job_id: int
    invoice_id: int
    status: str


class RunOcrUseCase:
    def __init__(
        self,
        *,
        uow_factory: Callable[[], OcrUnitOfWork],
        engine: OcrEngine,
        dispatcher: InvoiceResultDispatcher,
    ) -> None:
        self._uow_factory = uow_factory
        self._engine = engine
        self._dispatcher = dispatcher

    def execute(self, job_id: int) -> RunOcrResult:
        with self._uow_factory() as uow:
            job = uow.jobs.get(job_id)
            if job is None:
                raise OcrJobNotFoundError(job_id)
            job.mark_processing()
            uow.jobs.save(job)

        try:
            result = self._engine.extract(job)
            self._dispatcher.dispatch(result)
        except Exception as exc:
            with self._uow_factory() as uow:
                failed = uow.jobs.get(job_id)
                if failed is not None:
                    failed.mark_failed(error_message=str(exc))
                    uow.jobs.save(failed)
            raise

        with self._uow_factory() as uow:
            completed = uow.jobs.get(job_id)
            if completed is None:
                raise OcrJobNotFoundError(job_id)
            completed.mark_completed(raw_text=result.raw_text)
            uow.jobs.save(completed)
            return RunOcrResult(
                job_id=job_id,
                invoice_id=completed.invoice_id,
                status=completed.status.value,
            )
