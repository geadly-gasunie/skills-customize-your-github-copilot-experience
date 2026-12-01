# Starter Code for Building REST APIs with FastAPI

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="FastAPI Assignment")

# Task 1: Create and run a FastAPI application
# TODO: Implement a root route that returns a welcome message.


# Task 2: Implement CRUD routes
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    category: str | None = None


items: dict[int, dict] = {}
next_item_id = 1


@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    # TODO: Store the item and return it with an assigned ID.
    pass


@app.get("/items")
def list_items(category: str | None = None):
    # Task 3: Filter items using the optional category query parameter.
    # TODO: Return all items, or filter them when category is provided.
    pass


@app.get("/items/{item_id}")
def get_item(item_id: int):
    # TODO: Return an item or raise HTTPException with status 404.
    pass


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    # TODO: Update an existing item or raise HTTPException with status 404.
    pass


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    # TODO: Delete an item or raise HTTPException with status 404.
    pass
