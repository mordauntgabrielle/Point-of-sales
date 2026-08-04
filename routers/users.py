from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services.users import UserService
from app.schemas.users import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

def get_srv(db: Session = Depends(get_db)):
    return UserService(db)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(p: UserCreate, s: UserService = Depends(get_srv)):
    return s.create_user(p.model_dump())

@router.get("/", response_model=List[UserResponse])
def read_users(s: UserService = Depends(get_srv)):
    return s.get_all_users()

@router.get("/{id}", response_model=UserResponse)
def read_user(id: int, s: UserService = Depends(get_srv)):
    return s.get_user(id)

@router.put("/{id}", response_model=UserResponse)
def update_user(id: int, p: UserUpdate, s: UserService = Depends(get_srv)):
    return s.update_user(id, p.model_dump())

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int, s: UserService = Depends(get_srv)):
    s.delete_user(id)