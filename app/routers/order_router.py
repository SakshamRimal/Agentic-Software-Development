from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.order_crud import (
    create_order,
    delete_order,
    get_order,
    get_orderdetails_for_order,
    get_orders,
    update_order,
)
from app.logger import get_logger
from app.schemas.order_schemas import (
    OrderCreate,
    OrderOut,
    OrderUpdate,
    OrderWithOrderDetails,
)

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[OrderOut])
async def list_orders(session: SessionDep):
    return await get_orders(session)


@router.get("/{order_number}", response_model=OrderOut)
async def read_order(order_number: int, session: SessionDep):
    order = await get_order(session, order_number)
    if not order:
        logger.warning("Order %s not found", order_number)
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.get("/{order_number}/orderdetails", response_model=OrderWithOrderDetails)
async def read_order_orderdetails(order_number: int, session: SessionDep):
    order = await get_order(session, order_number)
    if not order:
        logger.warning("Order %s not found", order_number)
        raise HTTPException(status_code=404, detail="Order not found")
    orderdetails = await get_orderdetails_for_order(session, order_number)
    return {"order": order, "order_details": orderdetails}


@router.post("/", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
async def create_order_endpoint(order_in: OrderCreate, session: SessionDep):
    try:
        return await create_order(session, order_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Order create failed")
        raise HTTPException(
            status_code=422, detail="Order create failed due to integrity error"
        ) from exc


@router.patch("/{order_number}", response_model=OrderOut)
async def update_order_endpoint(
    order_number: int, order_in: OrderUpdate, session: SessionDep
):
    order = await get_order(session, order_number)
    if not order:
        logger.warning("Order %s not found", order_number)
        raise HTTPException(status_code=404, detail="Order not found")
    try:
        return await update_order(session, order, order_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Order update failed")
        raise HTTPException(
            status_code=422, detail="Order update failed due to integrity error"
        ) from exc


@router.delete("/{order_number}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order_endpoint(order_number: int, session: SessionDep):
    order = await get_order(session, order_number)
    if not order:
        logger.warning("Order %s not found", order_number)
        raise HTTPException(status_code=404, detail="Order not found")
    try:
        await delete_order(session, order)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Order delete failed")
        raise HTTPException(
            status_code=409,
            detail="Order cannot be deleted because related records exist",
        ) from exc
