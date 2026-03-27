from sqlalchemy.orm import Session
from app.models.repayment import Repayment


class RepaymentRepository:

    def create(self, db: Session, data: dict):
        repayment = Repayment(**data)
        db.add(repayment)
        db.commit()
        db.refresh(repayment)
        return repayment

    def get_by_application(self, db: Session, application_id: int):
        return db.query(Repayment).filter(
            Repayment.loan_application_id == application_id
        ).all()

    def get_total_paid(self, db: Session, application_id: int):
        repayments = db.query(Repayment).filter(
            Repayment.loan_application_id == application_id
        ).all()

        return sum(r.amount_paid for r in repayments)