from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.customer_model import Customer
from app.schemas.customer_schemas import CustomerCreate, CustomerUpdate

logger = get_logger(__name__)


async def get_customers(session: AsyncSession) -> list[Customer]:
    logger.info("Fetching customers")
    result = await session.exec(select(Customer))
    return result.all()


async def get_customer(session: AsyncSession, customer_number: int) -> Customer | None:
    logger.info("Fetching customer %s", customer_number)
    return await session.get(Customer, customer_number)


async def create_customer(
    session: AsyncSession, customer_in: CustomerCreate
) -> Customer:
    logger.info("Creating customer %s", customer_in.customer_number)
    customer = Customer(**customer_in.model_dump())
    session.add(customer)
    await session.commit()
    await session.refresh(customer)
    return customer


async def update_customer(
    session: AsyncSession, customer: Customer, customer_in: CustomerUpdate
) -> Customer:
    logger.info("Updating customer %s", customer.customer_number)
    update_data = customer_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(customer, field, value)
    session.add(customer)
    await session.commit()
    await session.refresh(customer)
    return customer


async def delete_customer(session: AsyncSession, customer: Customer) -> None:
    logger.info("Deleting customer %s", customer.customer_number)
    session.delete(customer)
    await session.commit()
