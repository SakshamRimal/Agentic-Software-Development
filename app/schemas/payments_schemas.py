from datetime import datetime
from pydantic import BaseModel


class PaymentOut(BaseModel):
    payment_id: int
    customer_id : int 
    amount: float
    date: datetime


class PaymentCreate(BaseModel):
    customer_id: int
    amount: float 
    date: datetime
    
