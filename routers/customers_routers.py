from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.customer_service import CustomerService
from schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse

router = APIRouter(prefix="/customers", tags=["Customers"])

def get_customer_service(db: Session = Depends(get_db)): 
    return CustomerService(db)

@router.post("/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_new_customer(payload: CustomerCreate, service: CustomerService = Depends(get_customer_service)): 
    return service.create_customer(payload.model_dump())

@router.get("/", response_model=List[CustomerResponse])
def read_all_customers(service: CustomerService = Depends(get_customer_service)): 
    return service.get_all_customers()

@router.get("/{customers_id}", response_model=CustomerResponse)
def read_customer(customers_id: int, service: CustomerService = Depends(get_customer_service)): 
    return service.get_customer(customers_id)

@router.put("/{customers_id}", response_model=CustomerResponse)
def update_existing_customer(customers_id: int, payload: CustomerUpdate, service: CustomerService = Depends(get_customer_service)): 
    return service.update_customer(customers_id, payload.model_dump(exclude_unset=True))

@router.delete("/{customers_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_customer(customers_id: int, service: CustomerService = Depends(get_customer_service)): 
    service.delete_customer(customers_id)