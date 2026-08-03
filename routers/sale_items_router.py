from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.sale_item_service import SaleItemService
from schemas.sale_item import SaleItemResponse

router = APIRouter(prefix="/sale-items", tags=["Sale Items"])

def get_sale_item_service(db: Session = Depends(get_db)): return SaleItemService(db)

@router.get("/", response_model=List[SaleItemResponse])
def read_all_sale_items(service: SaleItemService = Depends(get_sale_item_service)): return service.get_all_sale_items()

@router.get("/{sale_items_id}", response_model=SaleItemResponse)
def read_sale_item(sale_items_id: int, service: SaleItemService = Depends(get_sale_item_service)): return service.get_sale_item(sale_items_id)

@router.get("/sale/{sale_id}", response_model=List[SaleItemResponse])
def read_items_by_sale_id(sales_id: int, service: SaleItemService = Depends(get_sale_item_service)): return service.get_items_by_sale(sales_id)