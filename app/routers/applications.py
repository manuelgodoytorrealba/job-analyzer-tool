from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.application import Application, ApplicationStatus
from app.schemas.application import ApplicationCreate

router = APIRouter()


# ✅ crear aplicación (usando schema)
@router.post("/")
def create_application(
    app_data: ApplicationCreate,
    db: Session = Depends(get_db),
):
    existing = db.query(Application).filter(
        Application.job_id == app_data.job_id
    ).first()

    if existing:
        return {
            "message": "Already applied",
            "application": existing
        }

    application = Application(
        job_id=app_data.job_id,
        channel=app_data.channel,
        notes=app_data.notes,
    )

    db.add(application)
    db.commit()
    db.refresh(application)

    return application


# ✅ listar con filtro
@router.get("/")
def get_applications(
    status: str = None,
    db: Session = Depends(get_db),
):
    query = db.query(Application)

    if status:
        query = query.filter(Application.status == status)

    return query.all()


# ✅ actualizar estado (CLAVE)
@router.patch("/{application_id}/status")
def update_application_status(
    application_id: str,
    status: str,
    db: Session = Depends(get_db),
):
    application = db.query(Application).filter(Application.id == application_id).first()

    if not application:
        return {"error": "Application not found"}

    application.status = status

    db.commit()
    db.refresh(application)

    return application