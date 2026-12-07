import pytest
from app import app, reset_tasks


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    reset_tasks()
    with app.test_client() as test_client:
        yield test_client
    reset_tasks()


def test_home_endpoint_describes_api(client):
    response = client.get("/")
    assert response.status_code == 200
    body = response.get_json()
    assert body["message"] == "Task Management API"
    assert "list_tasks" in body["endpoints"]


def test_health_endpoint_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_list_tasks_starts_empty(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_task_returns_created_task(client):
    response = client.post("/tasks", json={"title": "Prepare lab"})
    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "title": "Prepare lab",
        "completed": False
    }


def test_created_task_appears_in_list(client):
    client.post("/tasks", json={"title": "Run tests"})
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.get_json()[0]["title"] == "Run tests"


def test_create_task_rejects_blank_title(client):
    response = client.post("/tasks", json={"title": "   "})
    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_task_requires_json_content_type(client):
    response = client.post("/tasks", data="title=hello")
    assert response.status_code == 415


def test_create_task_rejects_non_object_json(client):
    response = client.post("/tasks", json=["not", "an", "object"])
    assert response.status_code == 400
