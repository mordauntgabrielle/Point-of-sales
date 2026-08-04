from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services.receipts import ReceiptService
from app.schemas.receipts import ReceiptCreate, ReceiptUpdate, ReceiptResponse

router = APIRouter(prefix="/receipts", tags=["Receipts"])

def get_srv(db: Session = Depends(get_db)):
    return ReceiptService(db)

@router.post("/", response_model=ReceiptResponse, status_code=status.HTTP_201_CREATED)
def create_receipt(p: ReceiptCreate, s: ReceiptService = Depends(get_srv)):
    return s.create_receipt(p.model_dump())

@router.get("/", response_model=List[ReceiptResponse])
def read_receipts(s: ReceiptService = Depends(get_srv)):
    return s.get_all_receipts()

@router.get("/{id}", response_model=ReceiptResponse)
def read_receipt(id: str, s: ReceiptService = Depends(get_srv)):
    return s.get_receipt(id)

@router.put("/{id}", response_model=ReceiptResponse)
def update_receipt(id: str, p: ReceiptUpdate, s: ReceiptService = Depends(get_srv)):
    return s.update_receipt(id, p.model_dump())

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_receipt(id: str, s: ReceiptService = Depends(get_srv)):
    s.delete_receipt(id)