from fastapi import FastAPI
from database import Base, engine
from routes import product_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="QuickCart Product Service")

app.include_router(product_routes.router, prefix="/products", tags=["Products"])

@app.get("/")
def root():
    return {"message": "QuickCart Product Service is running!"}

