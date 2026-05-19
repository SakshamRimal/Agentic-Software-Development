from typing import Optional
from datetime import date
from decimal import Decimal
from pydantic import field_validator

from app.schemas.base import SchemaBase, log_validation_error


class PaymentCreate(SchemaBase):
    customer_number: int
    check_number: str
    payment_date: date
    amount: Decimal

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, value: Decimal) -> Decimal:
        if value <= 0:
            log_validation_error("amount", value, "must be > 0")
            raise ValueError("amount must be > 0")
        return value

    @field_validator("payment_date")
    @classmethod
    def validate_payment_date(cls, value: date) -> date:
        if value > date.today():
            log_validation_error("payment_date", value, "cannot be in the future")
            raise ValueError("paymentDate cannot be in the future")
        return value


class PaymentOut(PaymentCreate):
    pass


class PaymentUpdate(SchemaBase):
    payment_date: Optional[date] = None
    amount: Optional[Decimal] = None

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, value: Optional[Decimal]) -> Optional[Decimal]:
        if value is None:
            return value
        if value <= 0:
            log_validation_error("amount", value, "must be > 0")
            raise ValueError("amount must be > 0")
        return value

    @field_validator("payment_date")
    @classmethod
    def validate_payment_date(cls, value: Optional[date]) -> Optional[date]:
        if value is None:
            return value
        if value > date.today():
            log_validation_error("payment_date", value, "cannot be in the future")
            raise ValueError("paymentDate cannot be in the future")
        return value
