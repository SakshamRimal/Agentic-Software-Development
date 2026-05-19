from typing import Annotated

from fastapi import APIRouter, Query

from app.core.database import SessionDep
from app.crud.orders_service import (
	create_order_service,
	get_order_by_id_service,
	get_orders_service,
	update_order_service,
	delete_order_service,
)
from app.schemas.orders_schemas import OrderCreate, OrderOut, OrderUpdate

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.get("", response_model=list[OrderOut])
def get_orders(
	session: SessionDep,
	offset: int = 0,
	limit: Annotated[int, Query(le=100)] = 100,
):
	orders = get_orders_service(session, offset, limit)
	return orders


@router.get("/{order_id}", response_model=OrderOut)
def get_order_by_id(session: SessionDep, order_id: int):
	order = get_order_by_id_service(session, order_id)
	return order


@router.post("", response_model=OrderOut)
def create_order(session: SessionDep, order: OrderCreate):
	new_order = create_order_service(session, order)
	return new_order


@router.patch("/{order_id}", response_model=OrderOut)
def update_order(session: SessionDep, order_id: int, order: OrderUpdate):
	updated_order = update_order_service(session, order_id, order)
	return updated_order


@router.delete("/{order_id}", response_model=OrderOut)
def delete_order(session: SessionDep, order_id: int):
	deleted_order = delete_order_service(session, order_id)
	return deleted_order
