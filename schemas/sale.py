from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional

class SaleItemCreate(BaseModel):
    product_id: int
    quantity: int

class SaleItemResponse(BaseModel):
    sale_item_id: int
    sale_id: int
    product_id: int
    quantity: int
    unit_price: float

    class Config:
        from_attributes = True

class SaleCreate(BaseModel):
    customer_id: Optional[int] = None
    user_id: int
    items: List[SaleItemCreate]

class SaleResponse(BaseModel):
    sale_id: int
    sale_date: datetime
    total_amount: float
    customer_id: Optional[int]
    user_id: int
    items: List[SaleItemResponse]

    class Config:
        from_attributes = True