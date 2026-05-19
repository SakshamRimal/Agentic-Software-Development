from datetime import date
from decimal import Decimal
from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey
from sqlmodel import SQLModel, Field


class Payment(SQLModel, table=True):
    __tablename__ = "payments"

    customer_number: int = Field(
        sa_column=Column(
            "customerNumber",
            Integer,
            ForeignKey("customers.customerNumber"),
            primary_key=True,
        )
    )
    check_number: str = Field(
        sa_column=Column("checkNumber", String(50), primary_key=True)
    )
    payment_date: date = Field(
        sa_column=Column("paymentDate", Date, nullable=False)
    )
    amount: Decimal = Field(
        sa_column=Column("amount", Numeric(10, 2), nullable=False)
    )
