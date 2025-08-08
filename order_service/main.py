from fastapi import FastAPI
from database import Base, engine
from routes import order_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="QuickCart Order Service")

app.include_router(order_routes.router, prefix="/orders", tags=["Orders"])

@app.get("/")
def root():
    return {"message": "QuickCart Order Service is running!"}
