from fastapi import APIRouter, Depends

from app.dependencies import get_order_service
from app.models import Order, OrderCreate
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=Order, status_code=201)
def create_order(data: OrderCreate, service: OrderService = Depends(get_order_service)) -> Order:
    return service.create_order(data)


@router.get("/{order_id}", response_model=Order)
def get_order(order_id: str, service: OrderService = Depends(get_order_service)) -> Order:
    return service.get_order(order_id)
