from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.productline_crud import (
    create_productline,
    delete_productline,
    get_productline,
    get_productlines,
    get_products_for_productline,
    update_productline,
)
from app.logger import get_logger
from app.schemas.productline_schemas import (
    ProductLineCreate,
    ProductLineOut,
    ProductLineUpdate,
    ProductLineWithProducts,
)

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[ProductLineOut])
async def list_productlines(session: SessionDep):
    return await get_productlines(session)


@router.get("/{product_line}", response_model=ProductLineOut)
async def read_productline(product_line: str, session: SessionDep):
    productline = await get_productline(session, product_line)
    if not productline:
        logger.warning("Product line %s not found", product_line)
        raise HTTPException(status_code=404, detail="Product line not found")
    return productline


@router.get("/{product_line}/products", response_model=ProductLineWithProducts)
async def read_productline_products(product_line: str, session: SessionDep):
    productline = await get_productline(session, product_line)
    if not productline:
        logger.warning("Product line %s not found", product_line)
        raise HTTPException(status_code=404, detail="Product line not found")
    products = await get_products_for_productline(session, product_line)
    return {"product_line": productline, "products": products}


@router.post("/", response_model=ProductLineOut, status_code=status.HTTP_201_CREATED)
async def create_productline_endpoint(
    productline_in: ProductLineCreate, session: SessionDep
):
    try:
        return await create_productline(session, productline_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Product line create failed")
        raise HTTPException(
            status_code=422, detail="Product line create failed due to integrity error"
        ) from exc


@router.patch("/{product_line}", response_model=ProductLineOut)
async def update_productline_endpoint(
    product_line: str, productline_in: ProductLineUpdate, session: SessionDep
):
    productline = await get_productline(session, product_line)
    if not productline:
        logger.warning("Product line %s not found", product_line)
        raise HTTPException(status_code=404, detail="Product line not found")
    try:
        return await update_productline(session, productline, productline_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Product line update failed")
        raise HTTPException(
            status_code=422, detail="Product line update failed due to integrity error"
        ) from exc


@router.delete("/{product_line}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_productline_endpoint(product_line: str, session: SessionDep):
    productline = await get_productline(session, product_line)
    if not productline:
        logger.warning("Product line %s not found", product_line)
        raise HTTPException(status_code=404, detail="Product line not found")
    try:
        await delete_productline(session, productline)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Product line delete failed")
        raise HTTPException(
            status_code=409,
            detail="Product line cannot be deleted because related records exist",
        ) from exc
