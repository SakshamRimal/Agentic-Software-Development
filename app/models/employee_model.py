from typing import Optional
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlmodel import SQLModel, Field


class Employee(SQLModel, table=True):
    __tablename__ = "employees"

    employee_number: int = Field(
        sa_column=Column("employeeNumber", Integer, primary_key=True)
    )
    last_name: str = Field(
        sa_column=Column("lastName", String(50), nullable=False)
    )
    first_name: str = Field(
        sa_column=Column("firstName", String(50), nullable=False)
    )
    extension: str = Field(
        sa_column=Column("extension", String(10), nullable=False)
    )
    email: str = Field(sa_column=Column("email", String(100), nullable=False))
    office_code: str = Field(
        sa_column=Column(
            "officeCode",
            String(10),
            ForeignKey("offices.officeCode"),
            nullable=False,
        )
    )
    reports_to: Optional[int] = Field(
        default=None,
        sa_column=Column(
            "reportsTo",
            Integer,
            ForeignKey("employees.employeeNumber"),
        ),
    )
    job_title: str = Field(
        sa_column=Column("jobTitle", String(50), nullable=False)
    )
