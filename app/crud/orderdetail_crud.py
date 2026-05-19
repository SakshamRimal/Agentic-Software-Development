from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.orderdetail_model import OrderDetail
from app.schemas.orderdetail_schemas import OrderDetailCreate, OrderDetailUpdate

logger = get_logger(__name__)


async def get_orderdetails(session: AsyncSession) -> list[OrderDetail]:
    logger.info("Fetching order details")
    result = await session.exec(select(OrderDetail))
    return result.all()


async def get_orderdetail(
    session: AsyncSession, order_number: int, product_code: str
) -> OrderDetail | None:
    logger.info("Fetching order detail %s/%s", order_number, product_code)
    return await session.get(OrderDetail, (order_number, product_code))


async def create_orderdetail(
    session: AsyncSession, orderdetail_in: OrderDetailCreate
) -> OrderDetail:
    logger.info(
        "Creating order detail %s/%s",
        orderdetail_in.order_number,
        orderdetail_in.product_code,
    )
    orderdetail = OrderDetail(**orderdetail_in.model_dump())
    session.add(orderdetail)
    await session.commit()
    await session.refresh(orderdetail)
    return orderdetail


async def update_orderdetail(
    session: AsyncSession,
    orderdetail: OrderDetail,
    orderdetail_in: OrderDetailUpdate,
) -> OrderDetail:
    logger.info(
        "Updating order detail %s/%s",
        orderdetail.order_number,
        orderdetail.product_code,
    )
    update_data = orderdetail_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(orderdetail, field, value)
    session.add(orderdetail)
    await session.commit()
    await session.refresh(orderdetail)
    return orderdetail


async def delete_orderdetail(session: AsyncSession, orderdetail: OrderDetail) -> None:
    logger.info(
        "Deleting order detail %s/%s",
        orderdetail.order_number,
        orderdetail.product_code,
    )
    session.delete(orderdetail)
    await session.commit()
