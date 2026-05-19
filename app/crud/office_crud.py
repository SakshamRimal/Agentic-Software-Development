from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.employee_model import Employee
from app.models.office_model import Office
from app.schemas.office_schemas import OfficeCreate, OfficeUpdate

logger = get_logger(__name__)


async def get_offices(session: AsyncSession) -> list[Office]:
    logger.info("Fetching offices")
    result = await session.exec(select(Office))
    return result.all()


async def get_office(session: AsyncSession, office_code: str) -> Office | None:
    logger.info("Fetching office %s", office_code)
    return await session.get(Office, office_code)


async def create_office(session: AsyncSession, office_in: OfficeCreate) -> Office:
    logger.info("Creating office %s", office_in.office_code)
    office = Office(**office_in.model_dump())
    session.add(office)
    await session.commit()
    await session.refresh(office)
    return office


async def update_office(
    session: AsyncSession, office: Office, office_in: OfficeUpdate
) -> Office:
    logger.info("Updating office %s", office.office_code)
    update_data = office_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(office, field, value)
    session.add(office)
    await session.commit()
    await session.refresh(office)
    return office


async def delete_office(session: AsyncSession, office: Office) -> None:
    logger.info("Deleting office %s", office.office_code)
    session.delete(office)
    await session.commit()


async def get_employees_for_office(
    session: AsyncSession, office_code: str
) -> list[Employee]:
    logger.info("Fetching employees for office %s", office_code)
    result = await session.exec(
        select(Employee).where(Employee.office_code == office_code)
    )
    return result.all()
