
import pytest
from unittest.mock import MagicMock
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


@pytest.fixture
def mock_db(monkeypatch):
    connection = MagicMock()
    cursor = connection.cursor.return_value

    cursor.fetchall.return_value = [
        {"id": 1, "name": "Adam Martin", "department": "IT"}
    ]

    monkeypatch.setattr(
        "app.get_db_connection", lambda: connection
    )

    return connection, cursor


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_employee_directory(client, mock_db):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Adam Martin" in response.data


def test_add_employee(client, mock_db):
    connection, cursor = mock_db

    response = client.post("/add", data={
        "name": "Test Employee",
        "department": "IT"
    })

    assert response.status_code == 302

    cursor.execute.assert_called_once_with(
        "INSERT INTO employees (name, department) VALUES (%s, %s)",
        ("Test Employee", "IT")
    )

    connection.commit.assert_called_once()


def test_delete_employee(client, mock_db):
    connection, cursor = mock_db

    response = client.post("/delete/1")

    assert response.status_code == 302

    cursor.execute.assert_called_once_with(
        "DELETE FROM employees WHERE id = %s",
        (1,)
    )

    connection.commit.assert_called_once()
