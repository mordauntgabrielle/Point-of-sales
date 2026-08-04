from pydantic import BaseModel

class ReceiptBase(BaseModel):
    receipt_number: str
    is_printed: bool

class ReceiptCreate(ReceiptBase):
    pass

class ReceiptUpdate(BaseModel):
    receipt_number: str | None = None
    is_printed: bool | None = None

class ReceiptResponse(ReceiptBase):
    
    class Config:
        from_attributes = True