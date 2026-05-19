from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.orderdetail_crud import (
    create_orderdetail,
    delete_orderdetail,
    get_orderdetail,
    get_orderdetails,
    update_orderdetail,
)
from app.logger import get_logger
from app.schemas.orderdetail_schemas import (
    OrderDetailCreate,
    OrderDetailOut,
    OrderDetailUpdate,
)

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[OrderDetailOut])
async def list_orderdetails(session: SessionDep):
    return await get_orderdetails(session)


@router.get("/{order_number}/{product_code}", response_model=OrderDetailOut)
async def read_orderdetail(order_number: int, product_code: str, session: SessionDep):
    orderdetail = await get_orderdetail(session, order_number, product_code)
    if not orderdetail:
        logger.warning("Order detail %s/%s not found", order_number, product_code)
        raise HTTPException(status_code=404, detail="Order detail not found")
    return orderdetail


@router.post("/", response_model=OrderDetailOut, status_code=status.HTTP_201_CREATED)
async def create_orderdetail_endpoint(
    orderdetail_in: OrderDetailCreate, session: SessionDep
):
    try:
        return await create_orderdetail(session, orderdetail_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Order detail create failed")
        raise HTTPException(
            status_code=422, detail="Order detail create failed due to integrity error"
        ) from exc


@router.patch("/{order_number}/{product_code}", response_model=OrderDetailOut)
async def update_orderdetail_endpoint(
    order_number: int,
    product_code: str,
    orderdetail_in: OrderDetailUpdate,
    session: SessionDep,
):
    orderdetail = await get_orderdetail(session, order_number, product_code)
    if not orderdetail:
        logger.warning("Order detail %s/%s not found", order_number, product_code)
        raise HTTPException(status_code=404, detail="Order detail not found")
    try:
        return await update_orderdetail(session, orderdetail, orderdetail_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Order detail update failed")
        raise HTTPException(
            status_code=422, detail="Order detail update failed due to integrity error"
        ) from exc


@router.delete(
    "/{order_number}/{product_code}", status_code=status.HTTP_204_NO_CONTENT
)
async def delete_orderdetail_endpoint(
    order_number: int, product_code: str, session: SessionDep
):
    orderdetail = await get_orderdetail(session, order_number, product_code)
    if not orderdetail:
        logger.warning("Order detail %s/%s not found", order_number, product_code)
        raise HTTPException(status_code=404, detail="Order detail not found")
    try:
        await delete_orderdetail(session, orderdetail)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Order detail delete failed")
        raise HTTPException(
            status_code=409,
            detail="Order detail cannot be deleted because related records exist",
        ) from exc
