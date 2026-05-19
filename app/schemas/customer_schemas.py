from typing import Optional
from decimal import Decimal
from app.schemas.base import SchemaBase


class CustomerCreate(SchemaBase):
    customer_number: int
    customer_name: str
    contact_last_name: str
    contact_first_name: str
    phone: str
    address_line1: str
    address_line2: Optional[str] = None
    city: str
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: str
    sales_rep_employee_number: Optional[int] = None
    credit_limit: Optional[Decimal] = None


class CustomerOut(CustomerCreate):
    pass


class CustomerUpdate(SchemaBase):
    customer_name: Optional[str] = None
    contact_last_name: Optional[str] = None
    contact_first_name: Optional[str] = None
    phone: Optional[str] = None
    address_line1: Optional[str] = None
    address_line2: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: Optional[str] = None
    sales_rep_employee_number: Optional[int] = None
    credit_limit: Optional[Decimal] = None
