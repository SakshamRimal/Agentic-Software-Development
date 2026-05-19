from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.payment_crud import (
    create_payment,
    delete_payment,
    get_payment,
    get_payments,
    update_payment,
)
from app.logger import get_logger
from app.schemas.payment_schemas import PaymentCreate, PaymentOut, PaymentUpdate

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[PaymentOut])
async def list_payments(session: SessionDep):
    return await get_payments(session)


@router.get("/{customer_number}/{check_number}", response_model=PaymentOut)
async def read_payment(customer_number: int, check_number: str, session: SessionDep):
    payment = await get_payment(session, customer_number, check_number)
    if not payment:
        logger.warning("Payment %s/%s not found", customer_number, check_number)
        raise HTTPException(status_code=404, detail="Payment not found")
    return payment


@router.post("/", response_model=PaymentOut, status_code=status.HTTP_201_CREATED)
async def create_payment_endpoint(payment_in: PaymentCreate, session: SessionDep):
    try:
        return await create_payment(session, payment_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Payment create failed")
        raise HTTPException(
            status_code=422, detail="Payment create failed due to integrity error"
        ) from exc


@router.patch("/{customer_number}/{check_number}", response_model=PaymentOut)
async def update_payment_endpoint(
    customer_number: int,
    check_number: str,
    payment_in: PaymentUpdate,
    session: SessionDep,
):
    payment = await get_payment(session, customer_number, check_number)
    if not payment:
        logger.warning("Payment %s/%s not found", customer_number, check_number)
        raise HTTPException(status_code=404, detail="Payment not found")
    try:
        return await update_payment(session, payment, payment_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Payment update failed")
        raise HTTPException(
            status_code=422, detail="Payment update failed due to integrity error"
        ) from exc


@router.delete(
    "/{customer_number}/{check_number}", status_code=status.HTTP_204_NO_CONTENT
)
async def delete_payment_endpoint(
    customer_number: int, check_number: str, session: SessionDep
):
    payment = await get_payment(session, customer_number, check_number)
    if not payment:
        logger.warning("Payment %s/%s not found", customer_number, check_number)
        raise HTTPException(status_code=404, detail="Payment not found")
    try:
        await delete_payment(session, payment)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Payment delete failed")
        raise HTTPException(
            status_code=409,
            detail="Payment cannot be deleted because related records exist",
        ) from exc
