
from fastapi import FastAPI

from app.core.database import create_db_and_tables
from app.routers.customers_router import router as customers_router
from app.routers.order_router import router as orders_router
from app.routers.payment_router import router as payment_router

app = FastAPI()

@app.on_event("startup")
def on_startup() -> None:
	create_db_and_tables()


app.include_router(customers_router)
app.include_router(orders_router)
app.include_router(payment_router)

@app.get("/health")
def health_check() -> dict:
	return {"status": "ok"}
