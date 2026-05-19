from sqlmodel import Field, SQLModel


class ProductLine(SQLModel, table=True):
    __tablename__ = "productlines"

    productLine: str = Field(primary_key=True, max_length=50)
