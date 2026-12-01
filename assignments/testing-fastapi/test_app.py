import pytest
from fastapi.testclient import TestClient

from app import app, items


@pytest.fixture
def client():
    items.clear()
    with TestClient(app) as test_client:
        yield test_client
    items.clear()


def test_welcome(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the items API"}


# Add your tests for the item endpoints below.
