from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.payment_service import PaymentService  # <-- Explicit path file target
from schemas.payment import PaymentCreate, PaymentResponse

router = APIRouter(prefix="/payments", tags=["Payments"])

def get_payment_service(db: Session = Depends(get_db)): 
    return PaymentService(db)

@router.post("/", response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
def record_payment(payload: PaymentCreate, service: PaymentService = Depends(get_payment_service)): 
    return service.create_payment(payload.model_dump())

@router.get("/", response_model=List[PaymentResponse])
def read_all_payments(service: PaymentService = Depends(get_payment_service)): 
    return service.get_all_payments()

@router.get("/{payments_id}", response_model=PaymentResponse)
def read_payment(payments_id: int, service: PaymentService = Depends(get_payment_service)): 
    return service.get_payment(payments_id)

@router.get("/sale/{sales_id}", response_model=List[PaymentResponse])
def read_sale_payments(sales_id: int, service: PaymentService = Depends(get_payment_service)): 
    return service.get_payments_for_sale(sales_id)