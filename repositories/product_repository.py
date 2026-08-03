from sqlalchemy.orm import Session
from model.product import Product

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db
        self.model = Product

    def get_by_id(self, product_id: int):
        return self.db.query(self.model).filter(self.model.id == product_id).first()

    def get_all(self):
        return self.db.query(self.model).all()

    def create(self, data: dict): 
        db_product = self.model(**data)
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product

    def update(self, product_id: int, data: dict):
        db_product = self.get_by_id(product_id)
        if db_product:
            for key, value in data.items():
                setattr(db_product, key, value)
            self.db.commit()
            self.db.refresh(db_product)
        return db_product

    def delete(self, product_id: int):
        db_product = self.get_by_id(product_id)
        if db_product:
            self.db.delete(db_product)
            self.db.commit()
            return True
        return False

    


        


        