from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import OrderCreate, OrderOut
from crud import create_order, get_orders, get_orders_by_user, update_order_status
from auth_dependency import get_current_user
from typing import List
import httpx
from config import PRODUCT_SERVICE_URL

router = APIRouter()

# Dummy product price lookup (later will call Product Service)
PRODUCT_PRICES = {
    "MacBook Pro": 3299.99,
    "iPhone 15": 1199.99,
    "AirPods": 199.99
}

@router.post("/", response_model=OrderOut)
async def place_order(order: OrderCreate,
                      db: Session = Depends(get_db),
                      current_user: str = Depends(get_current_user)):

    async with httpx.AsyncClient() as client:
        response = await client.get(f"{PRODUCT_SERVICE_URL}/find/by-name?name={order.product_name}")

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Product not found")

    product_data = response.json()

    price = product_data["price"]

    return create_order(db, current_user, order.product_name, order.quantity, price)
@router.get("/", response_model=List[OrderOut])
def list_orders(db: Session = Depends(get_db)):
    return get_orders(db)

@router.get("/my-orders", response_model=List[OrderOut])
def my_orders(db: Session = Depends(get_db),
              current_user: str = Depends(get_current_user)):
    return get_orders_by_user(db, current_user)

@router.put("/{order_id}/status")
def update_order_status_endpoint(order_id: int, status: str, db: Session = Depends(get_db)):
    order = update_order_status(db, order_id, status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": f"✅ Order {order_id} status updated to {status}"}
