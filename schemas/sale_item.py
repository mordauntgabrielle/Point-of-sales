from pydantic import BaseModel, Field
from typing import Optional

class SaleItemBase(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)

class SaleItemCreate(SaleItemBase):
    sale_id: int

class SaleItemUpdate(BaseModel):
    quantity: Optional[int] = Field(None, gt=0)

class SaleItemResponse(SaleItemBase):
    sale_item_id: int
    sale_id: int
    unit_price: float

    class Config:
        from_attributes = True