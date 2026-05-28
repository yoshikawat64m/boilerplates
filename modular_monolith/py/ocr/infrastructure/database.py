from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase

from shared.config import get_settings
from shared.sqlalchemy import build_engine, build_session_factory

settings = get_settings()
engine = build_engine(settings.ocr_database_url, module_name="ocr")
SessionLocal = build_session_factory(engine)


class OcrBase(DeclarativeBase):
    pass


def create_ocr_tables() -> None:
    from ocr.infrastructure import models

    OcrBase.metadata.create_all(bind=engine)
