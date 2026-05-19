import asyncio
from typing import Callable, List, Tuple

from fastapi import APIRouter, HTTPException

from app.crud.customers_service import get_customers_count
from app.crud.employees_service import get_employees_count
from app.crud.offices_service import get_offices_count
from app.crud.orderdetails_service import get_orderdetails_count
from app.crud.orders_service import get_orders_count
from app.crud.payments_service import get_payments_count
from app.crud.productlines_service import get_productlines_count
from app.crud.products_service import get_products_count
from app.logger import get_logger
from app.schemas.counts_schemas import CountResponse, OverallCountsResponse

logger = get_logger(__name__)

router = APIRouter()


async def _run_count(label: str, func: Callable[[], int]) -> int:
    logger.info("Count request started: %s", label)
    try:
        count = await asyncio.to_thread(func)
    except Exception as exc:
        logger.exception("Count request failed: %s", label)
        raise HTTPException(
            status_code=500, detail=f"Failed to fetch {label} count"
        ) from exc
    logger.info("Count request finished: %s", label)
    return count


@router.get("/customers/count", response_model=CountResponse)
async def customers_count() -> CountResponse:
    count = await _run_count("customers", get_customers_count)
    return CountResponse(table="customers", count=count)


@router.get("/orders/count", response_model=CountResponse)
async def orders_count() -> CountResponse:
    count = await _run_count("orders", get_orders_count)
    return CountResponse(table="orders", count=count)


@router.get("/products/count", response_model=CountResponse)
async def products_count() -> CountResponse:
    count = await _run_count("products", get_products_count)
    return CountResponse(table="products", count=count)


@router.get("/employees/count", response_model=CountResponse)
async def employees_count() -> CountResponse:
    count = await _run_count("employees", get_employees_count)
    return CountResponse(table="employees", count=count)


@router.get("/offices/count", response_model=CountResponse)
async def offices_count() -> CountResponse:
    count = await _run_count("offices", get_offices_count)
    return CountResponse(table="offices", count=count)


@router.get("/payments/count", response_model=CountResponse)
async def payments_count() -> CountResponse:
    count = await _run_count("payments", get_payments_count)
    return CountResponse(table="payments", count=count)


@router.get("/orderdetails/count", response_model=CountResponse)
async def orderdetails_count() -> CountResponse:
    count = await _run_count("orderdetails", get_orderdetails_count)
    return CountResponse(table="orderdetails", count=count)


@router.get("/productlines/count", response_model=CountResponse)
async def productlines_count() -> CountResponse:
    count = await _run_count("productlines", get_productlines_count)
    return CountResponse(table="productlines", count=count)


@router.get("/overall_counts", response_model=OverallCountsResponse)
async def overall_counts() -> OverallCountsResponse:
    labels_and_funcs: List[Tuple[str, Callable[[], int]]] = [
        ("customers", get_customers_count),
        ("orders", get_orders_count),
        ("products", get_products_count),
        ("employees", get_employees_count),
        ("offices", get_offices_count),
        ("payments", get_payments_count),
        ("orderdetails", get_orderdetails_count),
        ("productlines", get_productlines_count),
    ]

    tasks = [
        _run_count(label, func)
        for label, func in labels_and_funcs
    ]
    results = await asyncio.gather(*tasks)

    counts = {
        label: count
        for (label, _), count in zip(labels_and_funcs, results)
    }

    return OverallCountsResponse(**counts)
