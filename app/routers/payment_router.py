from typing import Annotated 
from fastapi import APIRouter , Query 
from app.core.database import SessionDep
from app.crud.payments_service import get_payements_service , get_payement_by_id_service , create_payement_service
from app.schemas.payments_schemas import PaymentCreate , PaymentOut 

router = APIRouter(
    prefix="/payments",
    tags=["Payments"]
)

@router.get("", response_model = list[PaymentOut])
def get_payments(session: SessionDep, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100):
    payments = get_payements_service(session, offset , limit)
    return payments
    

@router.get("/{payment_id}" , response_model = PaymentOut)
def get_payemeny_by_id(session: SessionDep , payment_id: int):
    payement = get_payement_by_id_service(session , payment_id)
    return payement

@router.post("" , response_model = PaymentOut)
def create_payment(session: SessionDep , payment: PaymentCreate):
    new_payment = create_payement_service(session , payment)
    return new_payment