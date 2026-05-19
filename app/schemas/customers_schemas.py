from typing import Optional
from pydantic import BaseModel


class CustomerCreate(BaseModel):
    name: str


class CustomerUpdate(BaseModel):
    name: Optional[str] = None


class CustomerOut(BaseModel):
    id: int
    name: str
