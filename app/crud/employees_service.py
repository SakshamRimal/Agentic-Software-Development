from sqlalchemy import func
from sqlmodel import Session, select

from app.core.database import engine
from app.logger import get_logger
from app.models.employees_model import Employee

logger = get_logger(__name__)


def get_employees_count() -> int:
    logger.info("Starting employees count")
    with Session(engine) as session:
        result = session.exec(select(func.count()).select_from(Employee)).one()
    count = int(result or 0)
    logger.info("Finished employees count: %s", count)
    return count
