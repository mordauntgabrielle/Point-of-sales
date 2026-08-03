from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.receipt_service import ReceiptService  # <-- Explicit path file target
from schemas.receipt import ReceiptResponse

router = APIRouter(prefix="/receipts", tags=["Receipts"])

def get_receipt_service(db: Session = Depends(get_db)): 
    return ReceiptService(db)

@router.get("/", response_model=List[ReceiptResponse])
def read_all_receipts(service: ReceiptService = Depends(get_receipt_service)): 
    return service.get_all_receipts()

@router.get("/{receipts_id}", response_model=ReceiptResponse)
def read_receipt(receipts_id: int, service: ReceiptService = Depends(get_receipt_service)): 
    return service.get_receipt(receipts_id)

@router.get("/sale/{sales_id}", response_model=ReceiptResponse)
def read_receipt_by_sale_id(sales_id: int, service: ReceiptService = Depends(get_receipt_service)): 
    return service.get_receipt_by_sale(sales_id)