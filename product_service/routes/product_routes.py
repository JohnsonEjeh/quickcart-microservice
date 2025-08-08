from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from database import get_db
import crud, schemas
from auth_dependency import get_current_user
from models import ProductDB

router = APIRouter()

@router.post("/", response_model=schemas.ProductOut)
def create_product(product: schemas.ProductCreate,
                   db: Session = Depends(get_db),
                   current_user: str = Depends(get_current_user)):
    #Only logged-in users can add products
    return crud.create_product(db, product)

@router.get("/", response_model=List[schemas.ProductOut])
def get_all_products(db: Session = Depends(get_db)):
    return crud.get_products(db)

@router.get("/find/by-name")
def get_product_by_name(name: str, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.name == name).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/{product_id}", response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/{product_id}", response_model=schemas.ProductOut)
def update_product(product_id: int,
                   updated: schemas.ProductUpdate,
                   db: Session = Depends(get_db),
                   current_user: str = Depends(get_current_user)):
    # Only logged-in users can update
    product = crud.update_product(db, product_id, updated)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.delete("/{product_id}")
def delete_product(product_id: int,
                   db: Session = Depends(get_db),
                   current_user: str = Depends(get_current_user)):
    # Only logged-in users can delete
    product = crud.delete_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}



