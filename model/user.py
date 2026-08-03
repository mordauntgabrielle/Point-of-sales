from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(36), unique=True, nullable=False)
    hashed_password = Column(String(36), nullable=False)
    full_name = Column(String(36), nullable=False)
    role = Column(String(20), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)

    sales = relationship("Sale", back_populates="user")