from typing import Optional
from datetime import date
from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey
from sqlmodel import SQLModel, Field


class Order(SQLModel, table=True):
    __tablename__ = "orders"

    order_number: int = Field(
        sa_column=Column("orderNumber", Integer, primary_key=True)
    )
    order_date: date = Field(
        sa_column=Column("orderDate", Date, nullable=False)
    )
    required_date: date = Field(
        sa_column=Column("requiredDate", Date, nullable=False)
    )
    shipped_date: Optional[date] = Field(
        default=None,
        sa_column=Column("shippedDate", Date),
    )
    status: str = Field(sa_column=Column("status", String(15), nullable=False))
    comments: Optional[str] = Field(
        default=None,
        sa_column=Column("comments", Text),
    )
    customer_number: int = Field(
        sa_column=Column(
            "customerNumber",
            Integer,
            ForeignKey("customers.customerNumber"),
            nullable=False,
        )
    )
