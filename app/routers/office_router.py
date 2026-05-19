from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.office_crud import (
    create_office,
    delete_office,
    get_employees_for_office,
    get_office,
    get_offices,
    update_office,
)
from app.logger import get_logger
from app.schemas.office_schemas import (
    OfficeCreate,
    OfficeOut,
    OfficeUpdate,
    OfficeWithEmployees,
)

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[OfficeOut])
async def list_offices(session: SessionDep):
    return await get_offices(session)


@router.get("/{office_code}", response_model=OfficeOut)
async def read_office(office_code: str, session: SessionDep):
    office = await get_office(session, office_code)
    if not office:
        logger.warning("Office %s not found", office_code)
        raise HTTPException(status_code=404, detail="Office not found")
    return office


@router.get("/{office_code}/employees", response_model=OfficeWithEmployees)
async def read_office_employees(office_code: str, session: SessionDep):
    office = await get_office(session, office_code)
    if not office:
        logger.warning("Office %s not found", office_code)
        raise HTTPException(status_code=404, detail="Office not found")
    employees = await get_employees_for_office(session, office_code)
    return {"office": office, "employees": employees}


@router.post("/", response_model=OfficeOut, status_code=status.HTTP_201_CREATED)
async def create_office_endpoint(office_in: OfficeCreate, session: SessionDep):
    try:
        return await create_office(session, office_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Office create failed")
        raise HTTPException(
            status_code=422, detail="Office create failed due to integrity error"
        ) from exc


@router.patch("/{office_code}", response_model=OfficeOut)
async def update_office_endpoint(
    office_code: str, office_in: OfficeUpdate, session: SessionDep
):
    office = await get_office(session, office_code)
    if not office:
        logger.warning("Office %s not found", office_code)
        raise HTTPException(status_code=404, detail="Office not found")
    try:
        return await update_office(session, office, office_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Office update failed")
        raise HTTPException(
            status_code=422, detail="Office update failed due to integrity error"
        ) from exc


@router.delete("/{office_code}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_office_endpoint(office_code: str, session: SessionDep):
    office = await get_office(session, office_code)
    if not office:
        logger.warning("Office %s not found", office_code)
        raise HTTPException(status_code=404, detail="Office not found")
    try:
        await delete_office(session, office)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Office delete failed")
        raise HTTPException(
            status_code=409,
            detail="Office cannot be deleted because related records exist",
        ) from exc
