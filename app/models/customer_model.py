from typing import Optional
from decimal import Decimal
from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlmodel import SQLModel, Field


class Customer(SQLModel, table=True):
    __tablename__ = "customers"

    customer_number: int = Field(
        sa_column=Column("customerNumber", Integer, primary_key=True)
    )
    customer_name: str = Field(
        sa_column=Column("customerName", String(50), nullable=False)
    )
    contact_last_name: str = Field(
        sa_column=Column("contactLastName", String(50), nullable=False)
    )
    contact_first_name: str = Field(
        sa_column=Column("contactFirstName", String(50), nullable=False)
    )
    phone: str = Field(sa_column=Column("phone", String(50), nullable=False))
    address_line1: str = Field(
        sa_column=Column("addressLine1", String(50), nullable=False)
    )
    address_line2: Optional[str] = Field(
        default=None,
        sa_column=Column("addressLine2", String(50)),
    )
    city: str = Field(sa_column=Column("city", String(50), nullable=False))
    state: Optional[str] = Field(
        default=None,
        sa_column=Column("state", String(50)),
    )
    postal_code: Optional[str] = Field(
        default=None,
        sa_column=Column("postalCode", String(15)),
    )
    country: str = Field(sa_column=Column("country", String(50), nullable=False))
    sales_rep_employee_number: Optional[int] = Field(
        default=None,
        sa_column=Column(
            "salesRepEmployeeNumber",
            Integer,
            ForeignKey("employees.employeeNumber"),
        ),
    )
    credit_limit: Optional[Decimal] = Field(
        default=None,
        sa_column=Column("creditLimit", Numeric(10, 2)),
    )
