from fastapi.testclient import TestClient


def test_create_order_valid_gifts_returns_201_with_total(client: TestClient) -> None:
    payload = {
        "child_id": "kid-1",
        "gifts": [{"sku": "TRAIN-01", "quantity": 2, "unit_price_cents": 500}],
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 201
    assert response.json()["total_cents"] == 1000


def test_create_order_empty_gifts_returns_validation_error(client: TestClient) -> None:
    response = client.post("/orders", json={"child_id": "kid-1", "gifts": []})
    assert response.status_code == 422
    assert response.json()["error"]["code"] == "validation_failed"


def test_get_order_unknown_id_returns_not_found_error(client: TestClient) -> None:
    response = client.get("/orders/missing")
    assert response.status_code == 404
    assert response.json() == {
        "error": {"code": "not_found", "message": "Order missing is not on the nice list."}
    }
