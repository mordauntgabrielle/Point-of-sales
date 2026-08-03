from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.sale_service import SaleService
from schemas.sale import SaleCreate, SaleResponse

router = APIRouter(prefix="/sales", tags=["Sales Transaction"])

def get_sale_service(db: Session = Depends(get_db)): 
    return SaleService(db)

@router.post("/", response_model=SaleResponse, status_code=status.HTTP_201_CREATED)
def checkout_basket(payload: SaleCreate, service: SaleService = Depends(get_sale_service)): 
    return service.process_checkout(payload.model_dump())

@router.get("/", response_model=List[SaleResponse])
def read_all_sales(service: SaleService = Depends(get_sale_service)): 
    return service.get_all_sales()

@router.get("/{sales_id}", response_model=SaleResponse)
def read_sale(sales_id: int, service: SaleService = Depends(get_sale_service)): 
    return service.get_sale(sales_id)

@router.delete("/{sales_id}", status_code=status.HTTP_204_NO_CONTENT)
def cancel_sale(sales_id: int, service: SaleService = Depends(get_sale_service)): 
    service.delete_sale(sales_id)