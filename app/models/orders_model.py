from datetime import datetime

from sqlmodel import Field, SQLModel

class Orders(SQLModel, table=True):
    __tablename__ = "orders"
    order_id: int | None = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customers.id")
    date: datetime
