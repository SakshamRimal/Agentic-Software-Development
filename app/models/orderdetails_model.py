from sqlmodel import Field, SQLModel


class OrderDetail(SQLModel, table=True):
    __tablename__ = "orderdetails"

    orderNumber: int = Field(primary_key=True)
    productCode: str = Field(primary_key=True, max_length=15)
