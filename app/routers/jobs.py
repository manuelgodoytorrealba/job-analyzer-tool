from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import desc

from app.services.scoring import calculate_score, classify_score
from app.core.database import get_db
from app.models.job import Job
from app.schemas.job import JobCreate

router = APIRouter()


@router.post("/")
def create_job(
    job_data: JobCreate,
    db: Session = Depends(get_db),
):
    # 🔍 comprobar duplicado por URL
    existing_job = db.query(Job).filter(Job.url == job_data.url).first()

    if existing_job:
        return {
            "message": "Job already exists",
            "job": existing_job
        }

    # 🧠 calcular score
    score = calculate_score(
        description=job_data.description,
        title=job_data.title,
        location=job_data.location
    )

    # 🎯 clasificar prioridad
    priority = classify_score(score)

    # 🧱 crear job
    job = Job(
        title=job_data.title,
        company=job_data.company,
        location=job_data.location,
        description=job_data.description,
        source=job_data.source,
        url=job_data.url,
        score=score,
        priority=priority
    )

    db.add(job)
    db.commit()
    db.refresh(job)

    return job


@router.get("/")
def get_jobs(
    status: str = None,
    min_score: int = None,
    limit: int = 50,
    db: Session = Depends(get_db),
):
    query = db.query(Job)

    if status:
        query = query.filter(Job.status == status)

    if min_score:
        query = query.filter(Job.score >= min_score)

    jobs = query.order_by(desc(Job.score)).limit(limit).all()

    return jobs