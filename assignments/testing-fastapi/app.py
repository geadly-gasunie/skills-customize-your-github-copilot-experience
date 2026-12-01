from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI()
items: dict[int, dict] = {}


class Item(BaseModel):
    name: str
    price: float = Field(gt=0)


@app.get("/")
def welcome():
    return {"message": "Welcome to the items API"}


@app.get("/items")
def list_items():
    return list(items.values())


@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    item_id = max(items, default=0) + 1
    stored_item = {"id": item_id, "name": item.name, "price": item.price}
    items[item_id] = stored_item
    return stored_item


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id]
