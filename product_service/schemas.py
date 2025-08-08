from pydantic import BaseModel,Field
from typing import Optional

class ProductBase(BaseModel):
    name: str
    description: str
    price: float

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name:  Optional[str] = Field(None, max_length=255)
    description: Optional[str] = Field(None, max_length=255)
    price: Optional[float] = Field(None, max_length=255)

class ProductOut(ProductBase):
    id: int

    class Config:
        from_attributes = True
