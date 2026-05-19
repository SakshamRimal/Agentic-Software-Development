from sqlmodel import Field, SQLModel


class Product(SQLModel, table=True):
    __tablename__ = "products"

    productCode: str = Field(primary_key=True, max_length=15)
