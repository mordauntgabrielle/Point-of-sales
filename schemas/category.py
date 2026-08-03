from pydantic import BaseModel, Field
from typing import Optional

class CategoryBase(BaseModel):
    category_name: str = Field(..., max_length=50)
    category_description: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    category_name: Optional[str] = Field(None, max_length=50)
    category_description: Optional[str] = None

class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True