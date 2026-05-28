from __future__ import annotations

from types import TracebackType

from sqlalchemy.orm import Session, sessionmaker

from ocr.infrastructure.database import SessionLocal
from ocr.infrastructure.repositories import SqlAlchemyOcrJobRepository


class SqlAlchemyOcrUnitOfWork:
    def __init__(self, session_factory: sessionmaker[Session] = SessionLocal) -> None:
        self._session_factory = session_factory
        self._session: Session | None = None
        self.jobs: SqlAlchemyOcrJobRepository

    def __enter__(self) -> SqlAlchemyOcrUnitOfWork:
        self._session = self._session_factory()
        self.jobs = SqlAlchemyOcrJobRepository(self._session)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        if self._session is None:
            return
        try:
            if exc_type is None:
                self._session.commit()
            else:
                self._session.rollback()
        finally:
            self._session.close()
