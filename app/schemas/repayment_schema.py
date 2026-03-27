from pydantic import BaseModel

class RepaymentCreate(BaseModel):
    loan_application_id: int
    amount_paid: float

class RepaymentResponse(BaseModel):
    id: int
    loan_application_id: int
    amount_paid: float
    payment_status: str

    class Config:
        from_attributes = True