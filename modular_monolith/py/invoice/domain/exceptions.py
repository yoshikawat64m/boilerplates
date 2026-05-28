class InvoiceNotFoundError(LookupError):
    def __init__(self, invoice_id: int) -> None:
        super().__init__(f"invoice not found: {invoice_id}")
        self.invoice_id = invoice_id
