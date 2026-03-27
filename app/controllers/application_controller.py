from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.schemas.application_schema import ApplicationCreate, ApplicationResponse
from app.services.application_service import ApplicationService
from app.core.database import SessionLocal

router = APIRouter(prefix="/loan-applications", tags=["Loan Applications"])

service = ApplicationService()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=ApplicationResponse)
def apply_loan(data: ApplicationCreate, db: Session = Depends(get_db)):
    return service.apply_loan(db, data)


@router.get("/{application_id}", response_model=ApplicationResponse)
def get_application(application_id: int, db: Session = Depends(get_db)):
    return service.get_application(db, application_id)


@router.get("/", response_model=list[ApplicationResponse])
def list_applications(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=100),
    db: Session = Depends(get_db)
):
    return service.list_applications(db, skip, limit)

@router.put("/{application_id}/status", response_model=ApplicationResponse)
def update_status(
    application_id: int,
    status: str,
    officer_id: int,
    approved_amount: float | None = None,
    db: Session = Depends(get_db)
):
    return service.update_status(
        db,
        application_id,
        status,
        officer_id,
        approved_amount
    )