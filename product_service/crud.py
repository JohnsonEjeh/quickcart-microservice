from sqlalchemy.orm import Session
from models import ProductDB
from schemas import ProductCreate, ProductUpdate

def create_product(db: Session, product: ProductCreate):
    new_product = ProductDB(**product.dict())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

def get_products(db: Session):
    return db.query(ProductDB).all()

def get_product_by_id(db: Session, product_id: int):
    return db.query(ProductDB).filter(ProductDB.id == product_id).first()

def update_product(db: Session, product_id: int, updated_data: ProductUpdate):
    product = get_product_by_id(db, product_id)
    if product:
        if updated_data.name is not None:
            product.name = updated_data.name
        if updated_data.description is not None:
            product.description = updated_data.description
        if updated_data.price is not None:
            product.price = updated_data.price
        db.commit()
        db.refresh(product)
    return product

def delete_product(db: Session, product_id: int):
    product = get_product_by_id(db, product_id)
    if product:
        db.delete(product)
        db.commit()
    return product
