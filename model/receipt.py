from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Receipt(Base):
    __tablename__ = "receipts"
    __table_args__ = (UniqueConstraint("sale_id", name="uq_receipt_sale_id"),)

    receipt_id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.sale_id"), nullable=False)
    receipt_number = Column(String, nullable=False, unique=True)
    issued_date = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    printed = Column(Boolean, nullable=False, default=False)

    sale = relationship("Sale", back_populates="receipt")