from __future__ import annotations

import os
from dataclasses import dataclass

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover - allows stdlib-only syntax checks.
    load_dotenv = None

if load_dotenv is not None:
    load_dotenv()


def _bool_env(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    app_env: str
    database_url: str
    invoice_database_url: str
    ocr_database_url: str
    celery_broker_url: str
    celery_result_backend: str
    auto_create_tables: bool


def get_settings() -> Settings:
    database_url = os.getenv(
        "DATABASE_URL",
        "mysql+pymysql://app:password@127.0.0.1:3306/modular_monolith?charset=utf8mb4",
    )
    return Settings(
        app_env=os.getenv("APP_ENV", "local"),
        database_url=database_url,
        invoice_database_url=os.getenv("INVOICE_DATABASE_URL", database_url),
        ocr_database_url=os.getenv("OCR_DATABASE_URL", database_url),
        celery_broker_url=os.getenv("CELERY_BROKER_URL", "redis://127.0.0.1:6379/0"),
        celery_result_backend=os.getenv("CELERY_RESULT_BACKEND", "redis://127.0.0.1:6379/1"),
        auto_create_tables=_bool_env("AUTO_CREATE_TABLES", True),
    )
