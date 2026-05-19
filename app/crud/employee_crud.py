from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.customer_model import Customer
from app.models.employee_model import Employee
from app.schemas.employee_schemas import EmployeeCreate, EmployeeUpdate

logger = get_logger(__name__)


async def get_employees(session: AsyncSession) -> list[Employee]:
    logger.info("Fetching employees")
    result = await session.exec(select(Employee))
    return result.all()


async def get_employee(session: AsyncSession, employee_number: int) -> Employee | None:
    logger.info("Fetching employee %s", employee_number)
    return await session.get(Employee, employee_number)


async def create_employee(session: AsyncSession, employee_in: EmployeeCreate) -> Employee:
    logger.info("Creating employee %s", employee_in.employee_number)
    employee = Employee(**employee_in.model_dump())
    session.add(employee)
    await session.commit()
    await session.refresh(employee)
    return employee


async def update_employee(
    session: AsyncSession, employee: Employee, employee_in: EmployeeUpdate
) -> Employee:
    logger.info("Updating employee %s", employee.employee_number)
    update_data = employee_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(employee, field, value)
    session.add(employee)
    await session.commit()
    await session.refresh(employee)
    return employee


async def delete_employee(session: AsyncSession, employee: Employee) -> None:
    logger.info("Deleting employee %s", employee.employee_number)
    session.delete(employee)
    await session.commit()


async def get_customers_for_employee(
    session: AsyncSession, employee_number: int
) -> list[Customer]:
    logger.info("Fetching customers for employee %s", employee_number)
    result = await session.exec(
        select(Customer).where(Customer.sales_rep_employee_number == employee_number)
    )
    return result.all()
