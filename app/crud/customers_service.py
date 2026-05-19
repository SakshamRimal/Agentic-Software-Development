from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session, select
from app.logger import logger
from app.models.customers_model import Customers
from app.schemas.customers_schemas import CustomerCreate, CustomerUpdate


def get_customers_service(session: Session, offset: int, limit: int) -> list[Customers]:
    try:
        statement = select(Customers).offset(offset).limit(limit)
        customers = session.exec(statement).all()
        logger.info("Fetched %s customers", len(customers))
        return customers
    except SQLAlchemyError as exc:
        logger.exception("Failed to fetch customers: %s", exc)
        raise


def create_customer_service(session: Session, customer: CustomerCreate) -> Customers:
    try:
        db_customer = Customers.validate(customer)
        session.add(db_customer)
        session.commit()
        session.refresh(db_customer)
        return db_customer
    except SQLAlchemyError as exc:
        logger.exception("Failed to create customer: %s", exc)
        raise


def get_customers_id_service(session: Session, customer_id: int) -> Customers:
    try:
        customer = session.get(Customers, customer_id)
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")
        return customer
    except SQLAlchemyError as exc:
        logger.exception("Failed to get customer: %s", exc)
        raise


def update_customer_service(
    session: Session, customer_id: int, customer_update: CustomerUpdate
) -> Customers:
    try:
        customer = session.get(Customers, customer_id)
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")

        update_data = customer_update.dict(exclude_unset=True)
        for field_name, value in update_data.items():
            setattr(customer, field_name, value)

        session.add(customer)
        session.commit()
        session.refresh(customer)
        logger.info("Updated customer %s", customer_id)
        return customer
    except SQLAlchemyError as exc:
        logger.exception("Failed to update customer: %s", exc)
        raise


def delete_customer_service(session: Session, customer_id: int) -> Customers:
    try:
        customer = session.get(Customers, customer_id)
        if not customer:
            raise HTTPException(status_code=404, detail="Customer not found")

        session.delete(customer)
        session.commit()
        logger.info("Deleted customer %s", customer_id)
        return customer
    except SQLAlchemyError as exc:
        logger.exception("Failed to delete customer: %s", exc)
        raise

