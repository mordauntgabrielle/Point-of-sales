from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.category_service import CategoryService  # <-- Explicit path file target
from schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse

router = APIRouter(prefix="/categories", tags=["Categories"])

def get_category_service(db: Session = Depends(get_db)): 
    return CategoryService(db)

@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_new_category(payload: CategoryCreate, service: CategoryService = Depends(get_category_service)): 
    return service.create_category(payload.model_dump())

@router.get("/", response_model=List[CategoryResponse])
def read_all_categories(service: CategoryService = Depends(get_category_service)): 
    return service.get_all_categories()

@router.get("/{categories_id}", response_model=CategoryResponse)
def read_category(categories_id: int, service: CategoryService = Depends(get_category_service)): 
    return service.get_category(categories_id)

@router.put("/{categories_id}", response_model=CategoryResponse)
def update_existing_category(categories_id: int, payload: CategoryUpdate, service: CategoryService = Depends(get_category_service)): 
    return service.update_category(categories_id, payload.model_dump(exclude_unset=True))

@router.delete("/{categories_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_category(categories_id: int, service: CategoryService = Depends(get_category_service)): 
    service.delete_category(categories_id)