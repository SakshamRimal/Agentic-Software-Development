from typing import Optional, Literal
from datetime import date
from pydantic import model_validator

from app.schemas.base import SchemaBase, log_validation_error
from app.schemas.orderdetail_schemas import OrderDetailOut

OrderStatus = Literal[
    "Shipped",
    "Resolved",
    "Cancelled",
    "On Hold",
    "Disputed",
    "In Process",
]


class OrderCreate(SchemaBase):
    order_number: int
    order_date: date
    required_date: date
    shipped_date: Optional[date] = None
    status: OrderStatus
    comments: Optional[str] = None
    customer_number: int

    @model_validator(mode="after")
    def validate_required_date(self):
        if self.required_date <= self.order_date:
            log_validation_error(
                "required_date",
                self.required_date,
                "must be after orderDate",
            )
            raise ValueError("requiredDate must be after orderDate")
        return self


class OrderOut(OrderCreate):
    pass


class OrderUpdate(SchemaBase):
    order_date: Optional[date] = None
    required_date: Optional[date] = None
    shipped_date: Optional[date] = None
    status: Optional[OrderStatus] = None
    comments: Optional[str] = None
    customer_number: Optional[int] = None

    @model_validator(mode="after")
    def validate_required_date(self):
        if self.order_date is not None and self.required_date is not None:
            if self.required_date <= self.order_date:
                log_validation_error(
                    "required_date",
                    self.required_date,
                    "must be after orderDate",
                )
                raise ValueError("requiredDate must be after orderDate")
        return self


class OrderWithOrderDetails(SchemaBase):
    order: OrderOut
    order_details: list[OrderDetailOut]
