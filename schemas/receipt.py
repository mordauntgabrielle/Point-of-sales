from pydantic import BaseModel, Field
from datetime import datetime

class ReceiptResponse(BaseModel):
    receipt_id: int
    receipt_number: str = Field(..., max_length=50)
    sale_id: int
    issued_at: datetime

    class Config:
        from_attributes = True