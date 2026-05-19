from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.orderdetails_model import OrderDetail

logger = get_logger(__name__)


def get_orderdetails_count() -> int:
    logger.info("Starting orderdetails count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(OrderDetail)).one()
    count = int(result or 0)
    logger.info("Finished orderdetails count: %s", count)
    return count
