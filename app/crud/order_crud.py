from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.order_model import Order
from app.models.orderdetail_model import OrderDetail
from app.schemas.order_schemas import OrderCreate, OrderUpdate

logger = get_logger(__name__)


async def get_orders(session: AsyncSession) -> list[Order]:
    logger.info("Fetching orders")
    result = await session.exec(select(Order))
    return result.all()


async def get_order(session: AsyncSession, order_number: int) -> Order | None:
    logger.info("Fetching order %s", order_number)
    return await session.get(Order, order_number)


async def create_order(session: AsyncSession, order_in: OrderCreate) -> Order:
    logger.info("Creating order %s", order_in.order_number)
    order = Order(**order_in.model_dump())
    session.add(order)
    await session.commit()
    await session.refresh(order)
    return order


async def update_order(
    session: AsyncSession, order: Order, order_in: OrderUpdate
) -> Order:
    logger.info("Updating order %s", order.order_number)
    update_data = order_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    session.add(order)
    await session.commit()
    await session.refresh(order)
    return order


async def delete_order(session: AsyncSession, order: Order) -> None:
    logger.info("Deleting order %s", order.order_number)
    session.delete(order)
    await session.commit()


async def get_orderdetails_for_order(
    session: AsyncSession, order_number: int
) -> list[OrderDetail]:
    logger.info("Fetching order details for order %s", order_number)
    result = await session.exec(
        select(OrderDetail).where(OrderDetail.order_number == order_number)
    )
    return result.all()
