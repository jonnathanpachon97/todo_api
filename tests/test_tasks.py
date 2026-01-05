from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_task():
    response = client.post("/tasks", json={"title": "Aprender FastAPI"})
    assert response.status_code == 200

    data = response.json()
    assert data["title"] == "Aprender FastAPI"
    assert data["completed"] is False


def test_list_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_complete_task():
    response = client.post("/tasks", json={"title": "Completar tests"})
    assert response.status_code == 200

    task_id = response.json()["id"]

    response = client.put(f"/tasks/{task_id}")
    assert response.status_code == 200
    assert response.json()["completed"] is True
