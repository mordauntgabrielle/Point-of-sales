from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services.suppliers import SupplierService
from app.schemas.suppliers import SupplierCreate, SupplierUpdate, SupplierResponse

router = APIRouter(prefix="/suppliers", tags=["Suppliers"])

def get_srv(db: Session = Depends(get_db)):
    return SupplierService(db)

@router.post("/", response_model=SupplierResponse, status_code=status.HTTP_201_CREATED)
def create_supplier(p: SupplierCreate, s: SupplierService = Depends(get_srv)):
    return s.create_supplier(p.model_dump())

@router.get("/", response_model=List[SupplierResponse])
def read_suppliers(s: SupplierService = Depends(get_srv)):
    return s.get_all_suppliers()

@router.get("/{id}", response_model=SupplierResponse)
def read_supplier(id: int, s: SupplierService = Depends(get_srv)):
    return s.get_supplier(id)

@router.put("/{id}", response_model=SupplierResponse)
def update_supplier(id: int, p: SupplierUpdate, s: SupplierService = Depends(get_srv)):
    return s.update_supplier(id, p.model_dump())

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_supplier(id: int, s: SupplierService = Depends(get_srv)):
    s.delete_supplier(id)