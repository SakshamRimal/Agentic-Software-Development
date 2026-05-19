from decimal import Decimal
from sqlalchemy import Column, Integer, String, Numeric, SmallInteger, ForeignKey
from sqlmodel import SQLModel, Field


class OrderDetail(SQLModel, table=True):
    __tablename__ = "orderdetails"

    order_number: int = Field(
        sa_column=Column(
            "orderNumber",
            Integer,
            ForeignKey("orders.orderNumber"),
            primary_key=True,
        )
    )
    product_code: str = Field(
        sa_column=Column(
            "productCode",
            String(15),
            ForeignKey("products.productCode"),
            primary_key=True,
        )
    )
    quantity_ordered: int = Field(
        sa_column=Column("quantityOrdered", Integer, nullable=False)
    )
    price_each: Decimal = Field(
        sa_column=Column("priceEach", Numeric(10, 2), nullable=False)
    )
    order_line_number: int = Field(
        sa_column=Column("orderLineNumber", SmallInteger, nullable=False)
    )
