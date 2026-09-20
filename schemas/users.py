from pydantic import BaseModel

class UserBase(BaseModel):
    username: str
    password_hash: str
    first_name: str
    last_name: str
    role: str
    is_active: bool

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    username: str | None = None
    password_hash: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    role: str | None = None
    is_active: bool | None = None

class UserResponse(UserBase):
    user_id: int

    class Config:
        from_attributes = True