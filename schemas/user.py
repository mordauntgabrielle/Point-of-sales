from pydantic import BaseModel, Field
from typing import Optional

class UserBase(BaseModel):
    username: str = Field(..., max_length=36)
    full_name: str = Field(..., max_length=36)
    role: str = Field(..., max_length=20)
    is_active: bool

class UserCreate(UserBase):
    hashed_password: str = Field(..., max_length=36)

class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, max_length=36)
    hashed_password: Optional[str] = Field(None, max_length=36)
    full_name: Optional[str] = Field(None, max_length=36)
    role: Optional[str] = Field(None, max_length=20)
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True