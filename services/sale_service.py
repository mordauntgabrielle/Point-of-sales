from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.sale_repository import SaleRepository
from repositories.product_repository import ProductRepository
from repositories.user_repository import UserRepository
from repositories.customer_repository import CustomerRepository
from model.sale import Sale
from model.sale_item import SaleItem

class SaleService:
    def __init__(self, db: Session):
        self.sale_repo = SaleRepository(db)
        self.product_repo = ProductRepository(db)
        self.user_repo = UserRepository(db)
        self.customer_repo = CustomerRepository(db)
        self.db = db

    def get_sale(self, sale_id: int):
        sale = self.sale_repo.get_by_id(sale_id)
        if not sale:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Sale record not found")
        return sale

    def get_all_sales(self):
        return self.sale_repo.get_all()

    def process_checkout(self, data: dict):
        if data.get("customer_id"):
            customer = self.customer_repo.get_by_id(data["customer_id"])
            if not customer:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
        
        user = self.user_repo.get_by_id(data["user_id"])
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        db_sale = Sale(customer_id=data.get("customer_id"), user_id=data["user_id"], total_amount=0.0)
        self.db.add(db_sale)
        self.db.flush()

        calculated_total = 0.0
        for item in data["items"]:
            product = self.product_repo.get_by_id(item["product_id"])
            if not product:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, 
                    detail=f"Product with ID {item['product_id']} does not exist"
                )

            if product.stock_quantity < item["quantity"]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Insufficient stock for {product.product_name}. Available: {product.stock_quantity}"
                )

            product.stock_quantity -= item["quantity"]
            item_subtotal = item["quantity"] * product.product_price
            calculated_total += item_subtotal

            db_item = SaleItem(
                sale_id=db_sale.sale_id,
                product_id=product.product_id,
                quantity=item["quantity"],
                unit_price=product.product_price
            )
            self.db.add(db_item)

        db_sale.total_amount = calculated_total
        return self.sale_repo.create(db_sale)

    def delete_sale(self, sale_id: int):
        self.get_sale(sale_id)
        return self.sale_repo.delete(sale_id)