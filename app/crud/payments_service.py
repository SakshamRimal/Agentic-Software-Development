from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlmodel import Session, select
from app.logger import logger
from app.models.customers_model import Customers
from app.models.payments_model import Payments 
from app.schemas.payments_schemas import PaymentCreate


def get_payements_service(session: Session , offset:int , limit: int) -> list[Payments]:
    try:
        statement = select(Payments).offset(offset).limit(limit)
        payments = session.exec(statement).all()
        logger.info("Fetched payments")
        return payments
    except SQLAlchemyError as exc:
        logger.exception("Failed to fetch payments: %s" , exc)
        raise
    
def get_payement_by_id_service(session: Session , payements_id: int) -> Payments:
    try:
        payements = session.get(Payments , payements_id)
        if not payements:
            raise HTTPException(status_code=404 , detail="Payment not found")
        return payements
    
    except SQLAlchemyError as exc:
        logger.exception("Failed to fetch the payment: %s" , exc)
        raise
    

def create_payement_service(session: Session , payement: PaymentCreate) -> Payments:
    try:
        customer = session.get(Customers , payement.customer_id)
        if not customer:
            raise HTTPException(status_code=400 , detail="Customer does not exist")
        db_payement = Payments.validate(payement)
        session.add(db_payement)
        session.commit()
        session.refresh(db_payement)
        logger.info("Created payment %s for customer %s" , db_payement.payment_id , payement.customer_id)
        return db_payement
    except SQLAlchemyError as exc:
        logger.exception("Failed to create payment: %s" , exc)
        raise

