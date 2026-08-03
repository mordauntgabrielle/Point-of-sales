from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from services.user_service import UserService
from schemas.user import UserCreate, UserUpdate, UserResponse

router = APIRouter(prefix="/users", tags=["Users"])

def get_user_service(db: Session = Depends(get_db)): 
    return UserService(db)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_new_user(payload: UserCreate, service: UserService = Depends(get_user_service)): 
    return service.create_user(payload.model_dump())

@router.get("/", response_model=List[UserResponse])
def read_all_users(service: UserService = Depends(get_user_service)): 
    return service.get_all_users()

@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: int, service: UserService = Depends(get_user_service)): 
    return service.get_user(user_id)

@router.put("/{user_id}", response_model=UserResponse)
def update_existing_user(user_id: int, payload: UserUpdate, service: UserService = Depends(get_user_service)): 
    return service.update_user(user_id, payload.model_dump(exclude_unset=True))

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_user(user_id: int, service: UserService = Depends(get_user_service)): 
    service.delete_user(user_id)