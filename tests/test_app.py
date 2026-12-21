
import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.db"),
        "SECRET_KEY": "test-secret"
    })

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"My Task Manager" in response.data


def test_add_task(client):
    response = client.post("/add", data={
        "title": "Learn Python",
        "description": "Practice Flask"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Learn Python" in response.data


def test_complete_task(client):
    client.post("/add", data={"title": "Test task"})

    response = client.post("/toggle/1", follow_redirects=True)

    assert response.status_code == 200
    assert b"Completed" in response.data


def test_edit_task(client):
    client.post("/add", data={"title": "Old task"})

    response = client.post("/edit/1", data={
        "title": "Updated task",
        "description": "Updated description"
    }, follow_redirects=True)

    assert response.status_code == 200
    assert b"Updated task" in response.data


def test_delete_task(client):
    client.post("/add", data={"title": "Task to delete"})

    response = client.post("/delete/1", follow_redirects=True)

    assert response.status_code == 200
    assert b"Task to delete" not in response.data


def test_empty_task_not_added(client):
    response = client.post("/add", data={
        "title": "   "
    }, follow_redirects=True)
