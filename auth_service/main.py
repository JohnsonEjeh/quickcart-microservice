from fastapi import FastAPI
from database import Base, engine
import routes

Base.metadata.create_all(engine)
app = FastAPI(title="QuickCart Auth Service")

app.include_router(routes.router, prefix="/auth", tags=["Auth"])

@app.get("/")
def root():
    return {"message": "QuickCart Auth Service is running!"}