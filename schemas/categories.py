from pydantic import BaseModel

class CategoryBase(BaseModel):
    category_name: str
    is_active: bool

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    category_name: str | None = None
    is_active: bool | None = None

class CategoryResponse(CategoryBase):
    category_id: int

    class Config:
        from_attributes = True