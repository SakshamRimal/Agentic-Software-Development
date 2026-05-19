from typing import Optional
from sqlalchemy import Column, String, Text, LargeBinary
from sqlmodel import SQLModel, Field


class ProductLine(SQLModel, table=True):
    __tablename__ = "productlines"

    product_line: str = Field(
        sa_column=Column("productLine", String(50), primary_key=True)
    )
    text_description: Optional[str] = Field(
        default=None,
        sa_column=Column("textDescription", String(4000)),
    )
    html_description: Optional[str] = Field(
        default=None,
        sa_column=Column("htmlDescription", Text),
    )
    image: Optional[bytes] = Field(
        default=None,
        sa_column=Column("image", LargeBinary),
    )
