from pydantic import BaseModel, Field
from typing import Optional

class ProductBase(BaseModel):
    barcode: Optional[str] = Field(None, max_length=50)
    product_name: str = Field(..., max_length=30)
    product_price: float
    stock_quantity: int
    category_id: int
    supplier_id: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    barcode: Optional[str] = Field(None, max_length=50)
    product_name: Optional[str] = Field(None, max_length=30)
    product_price: Optional[float] = None
    stock_quantity: Optional[int] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None

class ProductResponse(ProductBase):
    product_id: int

    class Config:
        from_attributes = True