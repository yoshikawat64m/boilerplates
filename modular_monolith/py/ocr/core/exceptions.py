class OcrJobNotFoundError(LookupError):
    def __init__(self, job_id: int) -> None:
        super().__init__(f"ocr job not found: {job_id}")
        self.job_id = job_id
