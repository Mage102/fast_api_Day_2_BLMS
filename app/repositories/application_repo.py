from sqlalchemy.orm import Session
from app.models.loan_application import LoanApplication


class ApplicationRepository:

    def create(self, db: Session, data: dict):
        application = LoanApplication(**data)
        db.add(application)
        db.commit()
        db.refresh(application)
        return application

    def get_by_id(self, db: Session, application_id: int):
        return db.query(LoanApplication).filter(
            LoanApplication.id == application_id
        ).first()

    def get_all(self, db: Session, skip: int = 0, limit: int = 10):
        return db.query(LoanApplication).offset(skip).limit(limit).all()

    def update_status(self, db: Session, application: LoanApplication, status: str, approved_amount: float = None, processed_by: int = None):
        application.status = status

        if approved_amount is not None:
            application.approved_amount = approved_amount

        if processed_by is not None:
            application.processed_by = processed_by

        db.commit()
        db.refresh(application)
        return application