from decimal import Decimal
from  pydantic import BaseModel

class ProductBase(BaseModel):
    product_name: str
    barcode: str
    category_id:int
    selling_price: Decimal
    reorder_level: int
    in_stock: int
    supplier_id: int
    

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    product_name: str | None = None
    barcode: str | None = None
    category_id:int | None = None
    selling_price: Decimal | None = None
    reorder_level: int | None = None
    in_stock: int | None = None
    supplier_id: int | None = None


class ProductResponse(ProductBase):
    product_id: int

    class Config:
        from_attributes = True