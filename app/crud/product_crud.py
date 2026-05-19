from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.orderdetail_model import OrderDetail
from app.models.product_model import Product
from app.schemas.product_schemas import ProductCreate, ProductUpdate

logger = get_logger(__name__)


async def get_products(session: AsyncSession) -> list[Product]:
    logger.info("Fetching products")
    result = await session.exec(select(Product))
    return result.all()


async def get_product(session: AsyncSession, product_code: str) -> Product | None:
    logger.info("Fetching product %s", product_code)
    return await session.get(Product, product_code)


async def create_product(session: AsyncSession, product_in: ProductCreate) -> Product:
    logger.info("Creating product %s", product_in.product_code)
    product = Product(**product_in.model_dump())
    session.add(product)
    await session.commit()
    await session.refresh(product)
    return product


async def update_product(
    session: AsyncSession, product: Product, product_in: ProductUpdate
) -> Product:
    logger.info("Updating product %s", product.product_code)
    update_data = product_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    session.add(product)
    await session.commit()
    await session.refresh(product)
    return product


async def delete_product(session: AsyncSession, product: Product) -> None:
    logger.info("Deleting product %s", product.product_code)
    session.delete(product)
    await session.commit()


async def get_orderdetails_for_product(
    session: AsyncSession, product_code: str
) -> list[OrderDetail]:
    logger.info("Fetching order details for product %s", product_code)
    result = await session.exec(
        select(OrderDetail).where(OrderDetail.product_code == product_code)
    )
    return result.all()
