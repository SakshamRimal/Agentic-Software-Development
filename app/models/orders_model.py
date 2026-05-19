from sqlmodel import Field, SQLModel


class Order(SQLModel, table=True):
    __tablename__ = "orders"

    orderNumber: int = Field(primary_key=True)
