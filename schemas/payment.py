from pydantic import BaseModel, Field
from datetime import datetime

class PaymentBase(BaseModel):
    sale_id: int
    payment_method: str = Field(..., max_length=30)
    amount_paid: float = Field(..., gt=0)

class PaymentCreate(PaymentBase):
    pass

class PaymentResponse(PaymentBase):
    payment_id: int
    payment_date: datetime

    class Config:
        from_attributes = True