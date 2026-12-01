# 📘 Assignment: Testing a FastAPI Application

## 🎯 Objective

Practice testing a REST API with `pytest` and FastAPI's `TestClient`. Write independent tests for successful requests, invalid input, and missing resources.

## 📝 Tasks

### 🛠️ Run Your First API Test

#### Description
Download `app.py` and `test_app.py` into the same folder. The sample API stores items in memory; each item has an integer `id`, a `name`, and a positive `price`.

#### Requirements
Completed tests should:

- Install the dependencies with `python -m pip install fastapi httpx pytest`
- Run the supplied test from that folder with `python -m pytest -q`
- Add a test that sends `GET /items` and checks for status `200` and an empty JSON list

### 🛠️ Test Successful Requests

#### Description
Use the provided client fixture to create and retrieve items. Each test starts with an empty collection.

#### Requirements
Completed tests should:

- Send `POST /items` with `{"name": "Notebook", "price": 5.0}` and assert status `201` and the returned item's fields, including its `id`
- Retrieve the created item using its returned ID and assert status `200` and matching JSON
- Create two items, then check that `GET /items` returns both

### 🛠️ Test Error Responses

#### Description
Check that the API rejects invalid requests and reports missing items without changing stored data.

#### Requirements
Completed tests should:

- Verify that creating an item with a missing name or a nonpositive price returns status `422`
- Verify that requesting an ID that does not exist returns status `404`
- Check that invalid requests leave the item list unchanged
- Use `pytest.mark.parametrize` for at least two invalid item payloads
- Run the complete test suite successfully with `python -m pytest -q`
