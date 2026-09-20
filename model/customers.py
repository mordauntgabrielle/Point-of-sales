from sqlalchemy import(
    Column,
    Integer,
    String,
    Boolean,
    DateTime
)
from app.database import Base

class Customer(Base):
    __tablename__="customers"

    customer_id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String, unique=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable = True)
    loyalty_points = Column(Integer, nullable=False)
    registration_date = Column(DateTime, nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)