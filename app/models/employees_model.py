from sqlmodel import Field, SQLModel


class Employee(SQLModel, table=True):
    __tablename__ = "employees"

    employeeNumber: int = Field(primary_key=True)
