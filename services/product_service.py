from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from repositories.product_repository import ProductRepository

class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)

    def get_product(self, product_id: int):
        product = self.repository.get_by_id(product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        return product

    def get_all_products(self):
        return self.repository.get_all()

    def create_product(self, data: dict):
        return self.repository.create(data)

    def update_product(self, product_id: int, data: dict):
        product = self.repository.update(product_id, data)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        return product

    def delete_product(self, product_id: int):
        success = self.repository.delete(product_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )
        return {"status": "success", "message": "Product deleted successfully"}