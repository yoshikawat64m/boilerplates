from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase

from shared.config import get_settings
from shared.sqlalchemy import build_engine, build_session_factory

settings = get_settings()
engine = build_engine(settings.invoice_database_url, module_name="invoice")
SessionLocal = build_session_factory(engine)


class InvoiceBase(DeclarativeBase):
    pass


def create_invoice_tables() -> None:
    from invoice.infrastructure import models

    InvoiceBase.metadata.create_all(bind=engine)
