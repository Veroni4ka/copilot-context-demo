from functools import lru_cache

from app.repositories.order_repository import OrderRepository
from app.services.order_service import OrderService


@lru_cache
def get_repository() -> OrderRepository:
    return OrderRepository()


def get_order_service() -> OrderService:
    return OrderService(get_repository())
