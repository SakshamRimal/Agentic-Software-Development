from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.customer_crud import (
    create_customer,
    delete_customer,
    get_customer,
    get_customers,
    update_customer,
)
from app.logger import get_logger
from app.schemas.customer_schemas import CustomerCreate, CustomerOut, CustomerUpdate

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[CustomerOut])
async def list_customers(session: SessionDep):
    return await get_customers(session)


@router.get("/{customer_number}", response_model=CustomerOut)
async def read_customer(customer_number: int, session: SessionDep):
    customer = await get_customer(session, customer_number)
    if not customer:
        logger.warning("Customer %s not found", customer_number)
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.post("/", response_model=CustomerOut, status_code=status.HTTP_201_CREATED)
async def create_customer_endpoint(customer_in: CustomerCreate, session: SessionDep):
    try:
        return await create_customer(session, customer_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Customer create failed")
        raise HTTPException(
            status_code=422, detail="Customer create failed due to integrity error"
        ) from exc


@router.patch("/{customer_number}", response_model=CustomerOut)
async def update_customer_endpoint(
    customer_number: int, customer_in: CustomerUpdate, session: SessionDep
):
    customer = await get_customer(session, customer_number)
    if not customer:
        logger.warning("Customer %s not found", customer_number)
        raise HTTPException(status_code=404, detail="Customer not found")
    try:
        return await update_customer(session, customer, customer_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Customer update failed")
        raise HTTPException(
            status_code=422, detail="Customer update failed due to integrity error"
        ) from exc


@router.delete("/{customer_number}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_customer_endpoint(customer_number: int, session: SessionDep):
    customer = await get_customer(session, customer_number)
    if not customer:
        logger.warning("Customer %s not found", customer_number)
        raise HTTPException(status_code=404, detail="Customer not found")
    try:
        await delete_customer(session, customer)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Customer delete failed")
        raise HTTPException(
            status_code=409,
            detail="Customer cannot be deleted because related records exist",
        ) from exc
