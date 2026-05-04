from sqlalchemy import Column, String, Integer, Text, DateTime
from datetime import datetime
from enum import Enum
import uuid

from app.core.database import Base


class JobStatus(str, Enum):
    NEW = "new"
    INTERESTING = "interesting"
    DISCARDED = "discarded"
    APPLIED = "applied"


class Job(Base):
    __tablename__ = "jobs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    title = Column(String, nullable=False)
    company = Column(String, nullable=False)
    location = Column(String, nullable=True)

    description = Column(Text, nullable=True)
    source = Column(String, nullable=True)
    url = Column(String, nullable=True)

    score = Column(Integer, default=0)
    priority = Column(String, default="low")

    status = Column(String, default=JobStatus.NEW.value)

    created_at = Column(DateTime, default=datetime.utcnow)