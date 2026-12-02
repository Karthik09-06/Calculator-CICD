from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_addition():
    response = client.post("/calculate", json={"operation": "add", "a": 5, "b": 3})
    assert response.status_code == 200
    assert response.json() == {"operation": "add", "result": 8}


def test_subtraction():
    response = client.post("/calculate", json={"operation": "subtract", "a": 5, "b": 3})
    assert response.status_code == 200
    assert response.json() == {"operation": "subtract", "result": 2}


def test_multiplication():
    response = client.post("/calculate", json={"operation": "multiply", "a": 5, "b": 3})
    assert response.status_code == 200
    assert response.json() == {"operation": "multiply", "result": 15}


def test_division():
    response1 = client.post("/calculate", json={"operation": "divide", "a": 6, "b": 3})
    assert response1.status_code == 200
    assert response1.json() == {"operation": "divide", "result": 2.0}


def test_division_by_zero():
    response2 = client.post("/calculate", json={"operation": "divide", "a": 5, "b": 0})
    assert response2.status_code == 400
    assert response2.json() == {"detail": "Cannot divide by zero"}


def test_invalid_operation():
    response3 = client.post("/calculate", json={"operation": "invalid", "a": 5, "b": 3})
    assert response3.status_code == 422

    error = response3.json()["detail"][0]
    assert error["loc"] == ["body", "operation"]
    assert error["type"] == "enum"


def test_invalid_input():
    response4 = client.post(
        "/calculate", json={"operation": "add", "a": "five", "b": 3}
    )
    assert response4.status_code == 422
    assert response4.json()["result"] == 999
