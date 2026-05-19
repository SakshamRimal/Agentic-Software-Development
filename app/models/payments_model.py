from datetime import datetime
from sqlmodel import Field, SQLModel


class Payments(SQLModel, table=True):
    __tablename__ = "payments"
    payment_id: int | None = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customers.id")
    amount: float
    date: datetime
