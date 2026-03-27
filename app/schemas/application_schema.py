from pydantic import BaseModel

class ApplicationCreate(BaseModel):
    user_id: int
    product_id: int
    requested_amount: float

class ApplicationResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    requested_amount: float
    approved_amount: float | None
    status: str

    class Config:
        from_attributes = True