# Import The Library
from fastapi import FastAPI, HTTPException

# Create The App
app = FastAPI()

items = [{"id": 1, "name": "Sayed"}, {"id": 2, "name": "Saidah"}]

@app.get("/")
def read_root():
    return {"message": "Hello, World!"}

@app.get("/items")
def get_items(name: str | None = None) -> list[dict[str, int | str]]:
    if name is None:
        return items
    return [item for item in items if item["name"] == name]

@app.get("/items/{item_id}")
def get_item_id(item_id: int) -> dict[str, int | str]:
    for item in items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item not found")


# Start your up using this command: uvicorn main:app --reload

# Open the docs : http://127.0.0.1:8000/docs | redoce

