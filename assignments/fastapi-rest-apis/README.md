# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a REST API in Python using the FastAPI framework. Students will create routes, accept request data, return JSON responses, and validate HTTP requests.

## 📝 Tasks

### 🛠️ Create and Run a FastAPI Application

#### Description
Set up a FastAPI application and define a basic route that confirms the API is running.

#### Requirements
Completed program should:

- Import `FastAPI` and create an application instance
- Define a `GET /` route
- Return a JSON object containing a welcome message
- Run locally with `uvicorn`

### 🛠️ Implement CRUD Routes

#### Description
Create routes that manage a collection of items in memory.

#### Requirements
Completed program should:

- Define a Pydantic model for item data
- Use `POST` to create an item
- Use `GET` to retrieve all items and one item by ID
- Use `PUT` to update an existing item
- Use `DELETE` to remove an item
- Return an appropriate response when an item is not found

### 🛠️ Add Validation and Query Parameters

#### Description
Improve the API with request validation and filtering query parameters.

#### Requirements
Completed program should:

- Validate required and optional item fields
- Return a `422` validation response for invalid request data
- Support at least one query parameter for filtering items
- Test the API endpoints through FastAPI's interactive documentation
