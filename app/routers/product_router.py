from fastapi import APIRouter, HTTPException, status
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionDep
from app.crud.product_crud import (
    create_product,
    delete_product,
    get_orderdetails_for_product,
    get_product,
    get_products,
    update_product,
)
from app.logger import get_logger
from app.schemas.product_schemas import (
    ProductCreate,
    ProductOut,
    ProductUpdate,
    ProductWithOrderDetails,
)

router = APIRouter()
logger = get_logger(__name__)


@router.get("/", response_model=list[ProductOut])
async def list_products(session: SessionDep):
    return await get_products(session)


@router.get("/{product_code}", response_model=ProductOut)
async def read_product(product_code: str, session: SessionDep):
    product = await get_product(session, product_code)
    if not product:
        logger.warning("Product %s not found", product_code)
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.get("/{product_code}/orderdetails", response_model=ProductWithOrderDetails)
async def read_product_orderdetails(product_code: str, session: SessionDep):
    product = await get_product(session, product_code)
    if not product:
        logger.warning("Product %s not found", product_code)
        raise HTTPException(status_code=404, detail="Product not found")
    orderdetails = await get_orderdetails_for_product(session, product_code)
    return {"product": product, "order_details": orderdetails}


@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def create_product_endpoint(product_in: ProductCreate, session: SessionDep):
    try:
        return await create_product(session, product_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Product create failed")
        raise HTTPException(
            status_code=422, detail="Product create failed due to integrity error"
        ) from exc


@router.patch("/{product_code}", response_model=ProductOut)
async def update_product_endpoint(
    product_code: str, product_in: ProductUpdate, session: SessionDep
):
    product = await get_product(session, product_code)
    if not product:
        logger.warning("Product %s not found", product_code)
        raise HTTPException(status_code=404, detail="Product not found")
    try:
        return await update_product(session, product, product_in)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Product update failed")
        raise HTTPException(
            status_code=422, detail="Product update failed due to integrity error"
        ) from exc


@router.delete("/{product_code}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product_endpoint(product_code: str, session: SessionDep):
    product = await get_product(session, product_code)
    if not product:
        logger.warning("Product %s not found", product_code)
        raise HTTPException(status_code=404, detail="Product not found")
    try:
        await delete_product(session, product)
    except IntegrityError as exc:
        await session.rollback()
        logger.exception("Product delete failed")
        raise HTTPException(
            status_code=409,
            detail="Product cannot be deleted because related records exist",
        ) from exc
