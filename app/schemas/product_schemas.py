from typing import Optional
from decimal import Decimal
from pydantic import Field, field_validator, model_validator

from app.schemas.base import SchemaBase, log_validation_error
from app.schemas.orderdetail_schemas import OrderDetailOut


class ProductCreate(SchemaBase):
    product_code: str
    product_name: str
    product_line: str
    product_scale: str
    product_vendor: str
    product_description: str
    quantity_in_stock: int
    buy_price: Decimal
    msrp: Decimal = Field(validation_alias="MSRP", serialization_alias="MSRP")

    @field_validator("quantity_in_stock")
    @classmethod
    def validate_quantity(cls, value: int) -> int:
        if value < 0:
            log_validation_error("quantity_in_stock", value, "must be >= 0")
            raise ValueError("quantityInStock must be >= 0")
        return value

    @field_validator("buy_price", "msrp")
    @classmethod
    def validate_price(cls, value: Decimal, info):
        if value <= 0:
            log_validation_error(info.field_name, value, "must be > 0")
            raise ValueError(f"{info.field_name} must be > 0")
        return value

    @model_validator(mode="after")
    def validate_msrp(self):
        if self.msrp < self.buy_price:
            log_validation_error("MSRP", self.msrp, "must be >= buyPrice")
            raise ValueError("MSRP must be >= buyPrice")
        return self


class ProductOut(ProductCreate):
    pass


class ProductUpdate(SchemaBase):
    product_name: Optional[str] = None
    product_line: Optional[str] = None
    product_scale: Optional[str] = None
    product_vendor: Optional[str] = None
    product_description: Optional[str] = None
    quantity_in_stock: Optional[int] = None
    buy_price: Optional[Decimal] = None
    msrp: Optional[Decimal] = Field(
        default=None, validation_alias="MSRP", serialization_alias="MSRP"
    )

    @field_validator("quantity_in_stock")
    @classmethod
    def validate_quantity(cls, value: Optional[int]) -> Optional[int]:
        if value is None:
            return value
        if value < 0:
            log_validation_error("quantity_in_stock", value, "must be >= 0")
            raise ValueError("quantityInStock must be >= 0")
        return value

    @field_validator("buy_price", "msrp")
    @classmethod
    def validate_price(cls, value: Optional[Decimal], info):
        if value is None:
            return value
        if value <= 0:
            log_validation_error(info.field_name, value, "must be > 0")
            raise ValueError(f"{info.field_name} must be > 0")
        return value

    @model_validator(mode="after")
    def validate_msrp(self):
        if self.msrp is not None and self.buy_price is not None:
            if self.msrp < self.buy_price:
                log_validation_error("MSRP", self.msrp, "must be >= buyPrice")
                raise ValueError("MSRP must be >= buyPrice")
        return self


class ProductWithOrderDetails(SchemaBase):
    product: ProductOut
    order_details: list[OrderDetailOut]
