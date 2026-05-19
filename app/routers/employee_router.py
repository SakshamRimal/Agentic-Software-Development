from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.employee_crud import (
    create_employee,
    delete_employee,
    get_customers_for_employee,
    get_employee,
    get_employees,
    update_employee,
)
from app.logger import get_logger
from app.schemas.employee_schemas import (
    EmployeeCreate,
    EmployeeOut,
    EmployeeUpdate,
    EmployeeWithCustomers,
)

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[EmployeeOut])
async def list_employees(session: SessionDep):
    return await get_employees(session)


@router.get("/{employee_number}", response_model=EmployeeOut)
async def read_employee(employee_number: int, session: SessionDep):
    employee = await get_employee(session, employee_number)
    if not employee:
        logger.warning("Employee %s not found", employee_number)
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee


@router.get("/{employee_number}/customers", response_model=EmployeeWithCustomers)
async def read_employee_customers(employee_number: int, session: SessionDep):
    employee = await get_employee(session, employee_number)
    if not employee:
        logger.warning("Employee %s not found", employee_number)
        raise HTTPException(status_code=404, detail="Employee not found")
    customers = await get_customers_for_employee(session, employee_number)
    return {"employee": employee, "customers": customers}


@router.post("/", response_model=EmployeeOut, status_code=status.HTTP_201_CREATED)
async def create_employee_endpoint(employee_in: EmployeeCreate, session: SessionDep):
    try:
        return await create_employee(session, employee_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Employee create failed")
        raise HTTPException(
            status_code=422, detail="Employee create failed due to integrity error"
        ) from exc


@router.patch("/{employee_number}", response_model=EmployeeOut)
async def update_employee_endpoint(
    employee_number: int, employee_in: EmployeeUpdate, session: SessionDep
):
    employee = await get_employee(session, employee_number)
    if not employee:
        logger.warning("Employee %s not found", employee_number)
        raise HTTPException(status_code=404, detail="Employee not found")
    try:
        return await update_employee(session, employee, employee_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Employee update failed")
        raise HTTPException(
            status_code=422, detail="Employee update failed due to integrity error"
        ) from exc


@router.delete("/{employee_number}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_employee_endpoint(employee_number: int, session: SessionDep):
    employee = await get_employee(session, employee_number)
    if not employee:
        logger.warning("Employee %s not found", employee_number)
        raise HTTPException(status_code=404, detail="Employee not found")
    try:
        await delete_employee(session, employee)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Employee delete failed")
        raise HTTPException(
            status_code=409,
            detail="Employee cannot be deleted because related records exist",
        ) from exc
