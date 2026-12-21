import uuid

from app.errors import NotFoundError, ValidationFailedError
from app.models import Order, OrderCreate
from app.repositories.order_repository import OrderRepository


class OrderService:
    def __init__(self, repository: OrderRepository) -> None:
        self._repository = repository

    def create_order(self, data: OrderCreate) -> Order:
        if not data.gifts:
            raise ValidationFailedError("Santa can't wrap an empty box: add at least one gift.")
        total = sum(i.quantity * i.unit_price_cents for i in data.gifts)
        order = Order(
            id=str(uuid.uuid4()),
            child_id=data.child_id,
            gifts=data.gifts,
            total_cents=total,
        )
        return self._repository.save(order)

    def get_order(self, order_id: str) -> Order:
        order = self._repository.get(order_id)
        if order is None:
            raise NotFoundError(f"Order {order_id} is not on the nice list.")
        return order
