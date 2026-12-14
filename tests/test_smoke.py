from fastapi.testclient import TestClient
from app.main import app
from app.store import reset_store

client = TestClient(app)


def setup_function():
    reset_store()


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_get_task():
    created = client.post("/tasks", json={"title": "Write tests"})
    assert created.status_code == 201
    task = created.json()
    assert task["title"] == "Write tests"
    assert task["status"] == "pending"

    fetched = client.get(f"/tasks/{task['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["id"] == task["id"]
