from __future__ import annotations

from ocr.infrastructure.task_queue import CeleryOcrTaskQueue
from ocr.infrastructure.uow import SqlAlchemyOcrUnitOfWork
from ocr.usecase.enqueue_ocr import EnqueueOcrCommand, EnqueueOcrUseCase


def enqueue_ocr(*, invoice_id: int, original_filename: str) -> int:
    usecase = EnqueueOcrUseCase(
        uow_factory=SqlAlchemyOcrUnitOfWork,
        task_queue=CeleryOcrTaskQueue(),
    )
    return usecase.execute(
        EnqueueOcrCommand(invoice_id=invoice_id, original_filename=original_filename)
    )
