from __future__ import annotations

from celery import Celery

from shared.config import get_settings

settings = get_settings()

celery_app = Celery(
    "modular_monolith",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
)


@celery_app.task(
    name="ocr.run_ocr",
    autoretry_for=(Exception,),
    retry_backoff=True,
    retry_kwargs={"max_retries": 3},
)
def run_ocr(job_id: int) -> dict[str, int | str]:
    from ocr.facade.task import run_ocr_job

    return run_ocr_job(job_id)
