from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.repayment_schema import RepaymentCreate, RepaymentResponse
from app.services.repayment_Service import RepaymentService
from app.core.database import SessionLocal

router = APIRouter(prefix="/repayments", tags=["Repayments"])

service = RepaymentService()


# 🔹 DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Add repayment
@router.post("/", response_model=RepaymentResponse)
def add_repayment(data: RepaymentCreate, db: Session = Depends(get_db)):
    return service.add_repayment(db, data)


# ✅ Get repayment history for a loan
@router.get("/loan/{application_id}", response_model=list[RepaymentResponse])
def get_repayments(application_id: int, db: Session = Depends(get_db)):
    return service.get_repayments(db, application_id)