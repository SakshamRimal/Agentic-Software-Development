from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.orders_model import Order

logger = get_logger(__name__)


def get_orders_count() -> int:
    logger.info("Starting orders count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(Order)).one()
    count = int(result or 0)
    logger.info("Finished orders count: %s", count)
    return count
