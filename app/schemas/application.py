from pydantic import BaseModel


class ApplicationCreate(BaseModel):
    job_id: str
    channel: str | None = None
    notes: str | None = None