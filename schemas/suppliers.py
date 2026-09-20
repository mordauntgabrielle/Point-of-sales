from pydantic import BaseModel

class SupplierBase(BaseModel):
    company_name: str
    contact_name: str
    phone_number: str
    email: str | None = None
    address: str | None = None
    is_active: bool

class SupplierCreate(SupplierBase):
    pass

class SupplierUpdate(BaseModel):
    company_name: str | None = None
    contact_name: str | None = None
    phone_number: str | None = None
    email: str | None = None
    address: str | None = None
    is_active: bool | None = None

class SupplierResponse(SupplierBase):
    supplier_id: int

    class Config:
        from_attributes = True