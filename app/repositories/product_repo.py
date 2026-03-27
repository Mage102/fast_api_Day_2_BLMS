from sqlalchemy.orm import Session
from app.models.loan_product import LoanProduct

class ProductRepository:

    def create(self, db: Session, data):
        obj = LoanProduct(**data)
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj

    def get_all(self, db: Session):
        return db.query(LoanProduct).all()

    def get_by_id(self, db: Session, id: int):
        return db.query(LoanProduct).filter(LoanProduct.id == id).first()