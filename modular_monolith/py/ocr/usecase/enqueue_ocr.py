from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from ocr.core.models import OcrJob
from ocr.core.ports import OcrTaskQueue
from ocr.usecase.uow import OcrUnitOfWork


@dataclass(frozen=True, slots=True)
class EnqueueOcrCommand:
    invoice_id: int
    original_filename: str


class EnqueueOcrUseCase:
    def __init__(
        self,
        *,
        uow_factory: Callable[[], OcrUnitOfWork],
        task_queue: OcrTaskQueue,
    ) -> None:
        self._uow_factory = uow_factory
        self._task_queue = task_queue

    def execute(self, command: EnqueueOcrCommand) -> int:
        job = OcrJob.new(
            invoice_id=command.invoice_id,
            original_filename=command.original_filename,
        )
        with self._uow_factory() as uow:
            saved = uow.jobs.add(job)
            if saved.id is None:
                raise RuntimeError("ocr job id was not assigned")
            job_id = saved.id

        self._task_queue.enqueue(job_id=job_id)
        return job_id
