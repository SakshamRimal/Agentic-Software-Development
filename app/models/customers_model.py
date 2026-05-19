from sqlmodel import Field, SQLModel


class Customers(SQLModel, table=True):
    __tablename__ = "customers"
    id: int | None = Field(default=None, primary_key=True)
    name: str


