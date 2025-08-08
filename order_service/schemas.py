from pydantic import BaseModel
from datetime import datetime

class OrderBase(BaseModel):
    product_name: str
    quantity: int

class OrderCreate(OrderBase):
    pass

class OrderOut(OrderBase):
    id: int
    user: str
    total_price: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
