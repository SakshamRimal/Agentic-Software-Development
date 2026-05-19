from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.productlines_model import ProductLine

logger = get_logger(__name__)


def get_productlines_count() -> int:
    logger.info("Starting productlines count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(ProductLine)).one()
    count = int(result or 0)
    logger.info("Finished productlines count: %s", count)
    return count
