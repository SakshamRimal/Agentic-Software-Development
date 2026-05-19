from typing import Optional
from app.schemas.base import SchemaBase
from app.schemas.product_schemas import ProductOut


class ProductLineCreate(SchemaBase):
    product_line: str
    text_description: Optional[str] = None
    html_description: Optional[str] = None
    image: Optional[bytes] = None


class ProductLineOut(SchemaBase):
    product_line: str
    text_description: Optional[str] = None
    html_description: Optional[str] = None


class ProductLineUpdate(SchemaBase):
    text_description: Optional[str] = None
    html_description: Optional[str] = None
    image: Optional[bytes] = None


class ProductLineWithProducts(SchemaBase):
    product_line: ProductLineOut
    products: list[ProductOut]
