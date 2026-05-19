from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.offices_model import Office

logger = get_logger(__name__)


def get_offices_count() -> int:
    logger.info("Starting offices count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(Office)).one()
    count = int(result or 0)
    logger.info("Finished offices count: %s", count)
    return count
