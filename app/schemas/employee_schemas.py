from typing import Optional
from pydantic import EmailStr
from app.schemas.base import SchemaBase
from app.schemas.customer_schemas import CustomerOut


class EmployeeCreate(SchemaBase):
    employee_number: int
    last_name: str
    first_name: str
    extension: str
    email: EmailStr
    office_code: str
    reports_to: Optional[int] = None
    job_title: str


class EmployeeOut(EmployeeCreate):
    pass


class EmployeeUpdate(SchemaBase):
    last_name: Optional[str] = None
    first_name: Optional[str] = None
    extension: Optional[str] = None
    email: Optional[EmailStr] = None
    office_code: Optional[str] = None
    reports_to: Optional[int] = None
    job_title: Optional[str] = None


class EmployeeWithCustomers(SchemaBase):
    employee: EmployeeOut
    customers: list[CustomerOut]
