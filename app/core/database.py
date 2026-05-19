from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine, select
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.logger import logger
from app.models import customers_model, orders_model, payments_model

# URL Format: postgresql+driver://username:password@host:port/database
DATABASE_URL = (
    "postgresql+psycopg2://"
    f"{settings.POSTGRES_USER}:{settings.POSTGRES_PASSWORD}"
    f"@{settings.POSTGRES_HOST}:{settings.POSTGRES_PORT}/{settings.POSTGRES_DB}"
)

engine = create_engine(DATABASE_URL)


def create_db_and_tables():
    try:
        SQLModel.metadata.create_all(engine)
        with engine.connect() as connection:
            connection.execute(select(1))
        logger.info("Database connected successfully")
    except SQLAlchemyError as exc:
        logger.exception("Database connection failed: %s", exc)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]