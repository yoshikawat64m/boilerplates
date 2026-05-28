from __future__ import annotations

from ocr.infrastructure.engine import MockOcrEngine
from ocr.infrastructure.invoice_dispatcher import InvoiceFacadeResultDispatcher
from ocr.infrastructure.uow import SqlAlchemyOcrUnitOfWork
from ocr.usecase.run_ocr import RunOcrUseCase


def run_ocr_job(job_id: int) -> dict[str, int | str]:
    result = RunOcrUseCase(
        uow_factory=SqlAlchemyOcrUnitOfWork,
        engine=MockOcrEngine(),
        dispatcher=InvoiceFacadeResultDispatcher(),
    ).execute(job_id)
    return {
        "job_id": result.job_id,
        "invoice_id": result.invoice_id,
        "status": result.status,
    }
