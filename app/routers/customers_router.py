from typing import Annotated

from fastapi import APIRouter, Query

from app.core.database import SessionDep
from app.crud.customers_service import (
    create_customer_service,
    delete_customer_service,
    get_customers_id_service,
    get_customers_service,
    update_customer_service,
)
from app.schemas.customers_schemas import CustomerCreate, CustomerOut , CustomerUpdate



router = APIRouter(
    prefix="/customers",
    tags=["Customers"]
)

@router.get("", response_model=list[CustomerOut])
def get_customers(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
):
    customers = get_customers_service(session, offset, limit)
    return customers


@router.post("", response_model=CustomerOut)
def create_customers(session: SessionDep, customer: CustomerCreate):
    new_customer = create_customer_service(session, customer)
    return new_customer


@router.get("/{customer_id}", response_model=CustomerOut)
def get_customer_by_id(session: SessionDep, customer_id: int):
    customer = get_customers_id_service(session, customer_id)
    return customer

@router.put("/{customer_id}", response_model=CustomerOut)
def update_customer(session: SessionDep , customer_id: int , customer_update: CustomerUpdate):
    update_customer = update_customer_service(session , customer_id , customer_update)
    return update_customer

@router.delete("/{customer_id}", response_model=CustomerOut)
def delete_customer(session: SessionDep , customer_id:int):
    delete_customer = delete_customer_service(session , customer_id)
    return delete_customer
    