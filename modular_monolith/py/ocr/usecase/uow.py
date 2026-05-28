from __future__ import annotations

from types import TracebackType
from typing import Protocol

from ocr.core.repositories import OcrJobRepository


class OcrUnitOfWork(Protocol):
    jobs: OcrJobRepository

    def __enter__(self) -> OcrUnitOfWork:
        raise NotImplementedError

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        raise NotImplementedError
