from decimal import Decimal
from sqlalchemy import Column, String, Integer, Numeric, Text, ForeignKey
from sqlmodel import SQLModel, Field


class Product(SQLModel, table=True):
    __tablename__ = "products"

    product_code: str = Field(
        sa_column=Column("productCode", String(15), primary_key=True)
    )
    product_name: str = Field(
        sa_column=Column("productName", String(70), nullable=False)
    )
    product_line: str = Field(
        sa_column=Column(
            "productLine",
            String(50),
            ForeignKey("productlines.productLine"),
            nullable=False,
        )
    )
    product_scale: str = Field(
        sa_column=Column("productScale", String(10), nullable=False)
    )
    product_vendor: str = Field(
        sa_column=Column("productVendor", String(50), nullable=False)
    )
    product_description: str = Field(
        sa_column=Column("productDescription", Text, nullable=False)
    )
    quantity_in_stock: int = Field(
        sa_column=Column("quantityInStock", Integer, nullable=False)
    )
    buy_price: Decimal = Field(
        sa_column=Column("buyPrice", Numeric(10, 2), nullable=False)
    )
    msrp: Decimal = Field(
        sa_column=Column("MSRP", Numeric(10, 2), nullable=False)
    )
