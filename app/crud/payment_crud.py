from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.payment_model import Payment
from app.schemas.payment_schemas import PaymentCreate, PaymentUpdate

logger = get_logger(__name__)


async def get_payments(session: AsyncSession) -> list[Payment]:
    logger.info("Fetching payments")
    result = await session.exec(select(Payment))
    return result.all()


async def get_payment(
    session: AsyncSession, customer_number: int, check_number: str
) -> Payment | None:
    logger.info("Fetching payment %s/%s", customer_number, check_number)
    return await session.get(Payment, (customer_number, check_number))


async def create_payment(session: AsyncSession, payment_in: PaymentCreate) -> Payment:
    logger.info("Creating payment %s/%s", payment_in.customer_number, payment_in.check_number)
    payment = Payment(**payment_in.model_dump())
    session.add(payment)
    await session.commit()
    await session.refresh(payment)
    return payment


async def update_payment(
    session: AsyncSession, payment: Payment, payment_in: PaymentUpdate
) -> Payment:
    logger.info("Updating payment %s/%s", payment.customer_number, payment.check_number)
    update_data = payment_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(payment, field, value)
    session.add(payment)
    await session.commit()
    await session.refresh(payment)
    return payment


async def delete_payment(session: AsyncSession, payment: Payment) -> None:
    logger.info("Deleting payment %s/%s", payment.customer_number, payment.check_number)
    session.delete(payment)
    await session.commit()
