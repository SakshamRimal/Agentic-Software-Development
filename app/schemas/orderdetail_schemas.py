from typing import Optional
from decimal import Decimal
from pydantic import field_validator

from app.schemas.base import SchemaBase, log_validation_error


class OrderDetailCreate(SchemaBase):
    order_number: int
    product_code: str
    quantity_ordered: int
    price_each: Decimal
    order_line_number: int

    @field_validator("quantity_ordered")
    @classmethod
    def validate_quantity(cls, value: int) -> int:
        if value <= 0:
            log_validation_error("quantity_ordered", value, "must be > 0")
            raise ValueError("quantityOrdered must be > 0")
        return value

    @field_validator("price_each")
    @classmethod
    def validate_price(cls, value: Decimal) -> Decimal:
        if value <= 0:
            log_validation_error("price_each", value, "must be > 0")
            raise ValueError("priceEach must be > 0")
        return value

    @field_validator("order_line_number")
    @classmethod
    def validate_line_number(cls, value: int) -> int:
        if value < 1 or value > 32767:
            log_validation_error("order_line_number", value, "must be 1..32767")
            raise ValueError("orderLineNumber must be between 1 and 32767")
        return value


class OrderDetailOut(OrderDetailCreate):
    pass


class OrderDetailUpdate(SchemaBase):
    quantity_ordered: Optional[int] = None
    price_each: Optional[Decimal] = None
    order_line_number: Optional[int] = None

    @field_validator("quantity_ordered")
    @classmethod
    def validate_quantity(cls, value: Optional[int]) -> Optional[int]:
        if value is None:
            return value
        if value <= 0:
            log_validation_error("quantity_ordered", value, "must be > 0")
            raise ValueError("quantityOrdered must be > 0")
        return value

    @field_validator("price_each")
    @classmethod
    def validate_price(cls, value: Optional[Decimal]) -> Optional[Decimal]:
        if value is None:
            return value
        if value <= 0:
            log_validation_error("price_each", value, "must be > 0")
            raise ValueError("priceEach must be > 0")
        return value

    @field_validator("order_line_number")
    @classmethod
    def validate_line_number(cls, value: Optional[int]) -> Optional[int]:
        if value is None:
            return value
        if value < 1 or value > 32767:
            log_validation_error("order_line_number", value, "must be 1..32767")
            raise ValueError("orderLineNumber must be between 1 and 32767")
        return value
