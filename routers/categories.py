from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services.categories import CategoryService
from app.schemas.categories import CategoryCreate, CategoryUpdate, CategoryResponse

router = APIRouter(prefix="/categories", tags=["Categories"])

def get_srv(db: Session = Depends(get_db)):
    return CategoryService(db)

@router.post("/", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(p: CategoryCreate, s: CategoryService = Depends(get_srv)):
    return s.create_category(p.model_dump())

@router.get("/", response_model=List[CategoryResponse])
def read_categories(s: CategoryService = Depends(get_srv)):
    return s.get_all_categories()

@router.get("/{id}", response_model=CategoryResponse)
def read_category(id: int, s: CategoryService = Depends(get_srv)):
    return s.get_category(id)

@router.put("/{id}", response_model=CategoryResponse)
def update_category(id: int, p: CategoryUpdate, s: CategoryService = Depends(get_srv)):
    return s.update_category(id, p.model_dump())

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(id: int, s: CategoryService = Depends(get_srv)):
    s.delete_category(id)