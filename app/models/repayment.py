from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Repayment(Base):
    __tablename__ = "repayments"

    id = Column(Integer, primary_key=True, index=True)

    loan_application_id = Column(Integer, ForeignKey("loan_applications.id"))
    amount_paid = Column(Float)
    payment_status = Column(String)

    loan_application = relationship("LoanApplication", back_populates="repayments")