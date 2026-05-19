from sqlmodel import Field, SQLModel


class Payment(SQLModel, table=True):
    __tablename__ = "payments"

    customerNumber: int = Field(primary_key=True)
    checkNumber: str = Field(primary_key=True, max_length=50)
