from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.payments_model import Payment

logger = get_logger(__name__)


def get_payments_count() -> int:
    logger.info("Starting payments count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(Payment)).one()
    count = int(result or 0)
    logger.info("Finished payments count: %s", count)
    return count
