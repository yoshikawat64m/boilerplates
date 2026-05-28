from __future__ import annotations

from ocr.core.ports import OcrTaskQueue


class CeleryOcrTaskQueue(OcrTaskQueue):
    def enqueue(self, *, job_id: int) -> None:
        from apps.task import celery_app

        celery_app.send_task("ocr.run_ocr", args=[job_id])
