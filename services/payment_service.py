from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from repositories.payment_repository import PaymentRepository
from repositories.sale_repository import SaleRepository

class PaymentService:
    def __init__(self, db: Session):
        self.repository = PaymentRepository(db)
        self.sale_repo = SaleRepository(db)

    def get_payment(self, payment_id: int):
        payment = self.repository.get_by_id(payment_id)
        if not payment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Payment record not found"
            )
        return payment

    def get_payments_for_sale(self, sale_id: int):
        return self.repository.get_by_sale_id(sale_id)

    def get_all_payments(self):
        return self.repository.get_all()

    def create_payment(self, data: dict):
        sale = self.sale_repo.get_by_id(data["sale_id"])
        if not sale:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, 
                detail="Linked sale transaction not found"
            )
        return self.repository.create(data)