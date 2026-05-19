from typing import Optional
from app.schemas.base import SchemaBase
from app.schemas.employee_schemas import EmployeeOut


class OfficeCreate(SchemaBase):
    office_code: str
    city: str
    phone: str
    address_line1: str
    address_line2: Optional[str] = None
    state: Optional[str] = None
    country: str
    postal_code: str
    territory: str


class OfficeOut(OfficeCreate):
    pass


class OfficeUpdate(SchemaBase):
    city: Optional[str] = None
    phone: Optional[str] = None
    address_line1: Optional[str] = None
    address_line2: Optional[str] = None
    state: Optional[str] = None
    country: Optional[str] = None
    postal_code: Optional[str] = None
    territory: Optional[str] = None


class OfficeWithEmployees(SchemaBase):
    office: OfficeOut
    employees: list[EmployeeOut]
