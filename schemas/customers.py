from pydantic import BaseModel

class CustomerBase(BaseModel):
    first_name: str
    last_name: str
    phone_number: str
    email: str | None = None
    points: int

class CustomerCreate(CustomerBase):
    pass

class CustomerUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    phone_number: str | None = None
    email: str | None = None
    points: int | None = None

class CustomerResponse(CustomerBase):
    customer_id: int

    class Config:
        from_attributes = True