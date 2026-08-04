from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel

class SaleBase(BaseModel):
    user_id: int
    customer_id: int | None = None
    total_amount: int
    discount_amount: Decimal
    tax_amount: Decimal
    payment_status: str
    receipt_number: str
    sale_date: datetime

class SaleCreate(SaleBase):
    pass

class SaleUpdate(BaseModel):
    user_id: int | None = None
    customer_id: int | None = None
    total_amount: int | None = None
    discount_amount: Decimal | None = None
    tax_amount: Decimal | None = None
    payment_status: str | None = None
    receipt_number: str | None = None
    sale_date: datetime | None = None

class SaleResponse(SaleBase):
    sale_id: int

    class Config:
        from_attributes = True