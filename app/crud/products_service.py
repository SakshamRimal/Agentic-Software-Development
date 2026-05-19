from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.products_model import Product

logger = get_logger(__name__)


def get_products_count() -> int:
    logger.info("Starting products count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(Product)).one()
    count = int(result or 0)
    logger.info("Finished products count: %s", count)
    return count
