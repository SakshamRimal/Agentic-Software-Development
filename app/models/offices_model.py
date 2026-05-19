from sqlmodel import Field, SQLModel


class Office(SQLModel, table=True):
    __tablename__ = "offices"

    officeCode: str = Field(primary_key=True, max_length=10)
