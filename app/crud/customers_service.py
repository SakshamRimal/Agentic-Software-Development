from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.customers_model import Customer

logger = get_logger(__name__)


def get_customers_count() -> int:
    logger.info("Starting customers count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(Customer)).one()
    count = int(result or 0)
    logger.info("Finished customers count: %s", count)
    return count
