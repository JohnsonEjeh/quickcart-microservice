from sqlalchemy import Column, Integer, Float, String, DateTime, func
from database import Base

class OrderDB(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user = Column(String, index=True)  # JWT “sub” (username/email)
    product_name = Column(String)
    quantity = Column(Integer)
    total_price = Column(Float)
    status = Column(String, default="PENDING")
    created_at = Column(DateTime, default=func.now())
