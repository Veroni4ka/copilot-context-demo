import pytest
from fastapi.testclient import TestClient

from app.dependencies import get_order_service
from app.main import app
from app.repositories.order_repository import OrderRepository
from app.services.order_service import OrderService


@pytest.fixture
def repository() -> OrderRepository:
    return OrderRepository()


@pytest.fixture
def client(repository: OrderRepository) -> TestClient:
    app.dependency_overrides[get_order_service] = lambda: OrderService(repository)
    yield TestClient(app)
    app.dependency_overrides.clear()
