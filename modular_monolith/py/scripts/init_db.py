from __future__ import annotations

from invoice.infrastructure.database import create_invoice_tables
from ocr.infrastructure.database import create_ocr_tables


def main() -> None:
    create_invoice_tables()
    create_ocr_tables()


if __name__ == "__main__":
    main()
