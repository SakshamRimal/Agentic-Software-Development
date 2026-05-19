from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from app.logger import get_logger
from app.models.product_model import Product
from app.models.productline_model import ProductLine
from app.schemas.productline_schemas import ProductLineCreate, ProductLineUpdate

logger = get_logger(__name__)


async def get_productlines(session: AsyncSession) -> list[ProductLine]:
    logger.info("Fetching product lines")
    result = await session.exec(select(ProductLine))
    return result.all()


async def get_productline(
    session: AsyncSession, product_line: str
) -> ProductLine | None:
    logger.info("Fetching product line %s", product_line)
    return await session.get(ProductLine, product_line)


async def create_productline(
    session: AsyncSession, productline_in: ProductLineCreate
) -> ProductLine:
    logger.info("Creating product line %s", productline_in.product_line)
    productline = ProductLine(**productline_in.model_dump())
    session.add(productline)
    await session.commit()
    await session.refresh(productline)
    return productline


async def update_productline(
    session: AsyncSession, productline: ProductLine, productline_in: ProductLineUpdate
) -> ProductLine:
    logger.info("Updating product line %s", productline.product_line)
    update_data = productline_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(productline, field, value)
    session.add(productline)
    await session.commit()
    await session.refresh(productline)
    return productline


async def delete_productline(session: AsyncSession, productline: ProductLine) -> None:
    logger.info("Deleting product line %s", productline.product_line)
    session.delete(productline)
    await session.commit()


async def get_products_for_productline(
    session: AsyncSession, product_line: str
) -> list[Product]:
    logger.info("Fetching products for product line %s", product_line)
    result = await session.exec(
        select(Product).where(Product.product_line == product_line)
    )
    return result.all()
