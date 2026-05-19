from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session, select
from app.logger import logger
from app.models.customers_model import Customers
from app.models.orders_model import Orders
from app.schemas.orders_schemas import OrderCreate, OrderUpdate


def get_orders_service(session: Session, offset: int, limit: int) -> list[Orders]:
    try:
        statement = select(Orders).offset(offset).limit(limit)
        orders = session.exec(statement).all()
        logger.info("Fetched %s orders", len(orders))
        return orders
    except SQLAlchemyError as exc:
        logger.exception("Failed to fetch orders : %s", exc)
        raise


def get_order_by_id_service(session: Session, order_id: int) -> Orders:
    try:
        order = session.get(Orders, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        return order
    except SQLAlchemyError as exc:
        logger.exception("Failed to fetch order: %s", exc)
        raise


def create_order_service(session: Session, order: OrderCreate) -> Orders:
    try:
        customer = session.get(Customers, order.customer_id)
        if not customer:
            raise HTTPException(status_code=400, detail="Customer does not exist")

        db_order = Orders.validate(order)
        session.add(db_order)
        session.commit()
        session.refresh(db_order)
        logger.info("Created order %s for customer %s", db_order.order_id, order.customer_id)
        return db_order
    except SQLAlchemyError as exc:
        logger.exception("Failed to create order: %s", exc)
        raise


def update_order_service(session: Session, order_id: int, order_update: OrderUpdate) -> Orders:
    try:
        order = session.get(Orders, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")

        update_data = order_update.dict(exclude_unset=True)
        if "customer_id" in update_data:
            customer = session.get(Customers, update_data["customer_id"])
            if not customer:
                raise HTTPException(status_code=400, detail="Customer does not exist")

        for field_name, value in update_data.items():
            setattr(order, field_name, value)

        session.add(order)
        session.commit()
        session.refresh(order)
        logger.info("Updated order %s", order_id)
        return order
    except SQLAlchemyError as exc:
        logger.exception("Failed to update order: %s", exc)
        raise



def delete_order_service(session: Session, order_id: int) -> Orders:
    try:
        order = session.get(Orders, order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")

        session.delete(order)
        session.commit()
        logger.info("Deleted order %s", order_id)
        return order
    except SQLAlchemyError as exc:
        logger.exception("Failed to delete order: %s", exc)
        raise

