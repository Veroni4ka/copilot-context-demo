from enum import Enum

from pydantic import BaseModel, Field


class OrderStatus(str, Enum):
    ON_LIST = "on_list"
    WRAPPED = "wrapped"
    SLEIGH_LOADED = "sleigh_loaded"
    CANCELLED = "cancelled"


class Gift(BaseModel):
    sku: str
    quantity: int = Field(gt=0)
    unit_price_cents: int = Field(ge=0)


class OrderCreate(BaseModel):
    child_id: str
    gifts: list[Gift]


class Order(BaseModel):
    id: str
    child_id: str
    gifts: list[Gift]
    status: OrderStatus = OrderStatus.ON_LIST
    total_cents: int
