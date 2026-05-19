from datetime import datetime
from pydantic import BaseModel


class OrderCreate(BaseModel):
    customer_id: int
    date: datetime


class OrderUpdate(BaseModel):
    customer_id: int | None = None
    date: datetime | None = None


class OrderOut(BaseModel):
    order_id: int
    customer_id: int
    date: datetime
