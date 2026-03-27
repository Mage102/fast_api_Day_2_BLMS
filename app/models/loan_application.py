from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("loan_products.id"))
    processed_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    requested_amount = Column(Float)
    approved_amount = Column(Float, nullable=True)
    status = Column(String, default="pending")

    user = relationship("User", back_populates="loan_applications", foreign_keys=[user_id])

    officer = relationship("User", back_populates="processed_loans", foreign_keys=[processed_by])

    product = relationship("LoanProduct", back_populates="applications")

    repayments = relationship("Repayment", back_populates="loan_application")