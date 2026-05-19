from typing import Optional
from sqlalchemy import Column, String
from sqlmodel import SQLModel, Field


class Office(SQLModel, table=True):
    __tablename__ = "offices"

    office_code: str = Field(
        sa_column=Column("officeCode", String(10), primary_key=True)
    )
    city: str = Field(sa_column=Column("city", String(50), nullable=False))
    phone: str = Field(sa_column=Column("phone", String(50), nullable=False))
    address_line1: str = Field(
        sa_column=Column("addressLine1", String(50), nullable=False)
    )
    address_line2: Optional[str] = Field(
        default=None,
        sa_column=Column("addressLine2", String(50)),
    )
    state: Optional[str] = Field(
        default=None,
        sa_column=Column("state", String(50)),
    )
    country: str = Field(sa_column=Column("country", String(50), nullable=False))
    postal_code: str = Field(
        sa_column=Column("postalCode", String(15), nullable=False)
    )
    territory: str = Field(
        sa_column=Column("territory", String(10), nullable=False)
    )
