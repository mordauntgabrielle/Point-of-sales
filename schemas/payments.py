from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel

class PaymentBase(BaseModel):
    sale_id: int
    payment_method: str
    amount_paid: Decimal
    payment_date: datetime

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    sale_id: int | None = None
    payment_method: str | None = None
    amount_paid: Decimal | None = None
    payment_date: datetime | None = None

class PaymentResponse(PaymentBase):
    payment_id: int

    class Config:
        from_attributes = True