from sqlalchemy import Column, String, DateTime, ForeignKey, Text
from datetime import datetime
from enum import Enum
import uuid

from app.core.database import Base


class ApplicationStatus(str, Enum):
    NEW = "new"
    APPLIED = "applied"
    RECRUITER_CONTACTED = "recruiter_contacted"
    INTERVIEW = "interview"
    TECHNICAL_TEST = "technical_test"
    OFFER = "offer"
    REJECTED = "rejected"
    GHOSTED = "ghosted"


class Application(Base):
    __tablename__ = "applications"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    job_id = Column(String, ForeignKey("jobs.id"))

    status = Column(String, default=ApplicationStatus.APPLIED.value)

    channel = Column(String, nullable=True)
    applied_at = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)