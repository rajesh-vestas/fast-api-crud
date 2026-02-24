from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="Items CRUD API")

# --- In-memory "database" ---
db: dict[int, dict] = {}
counter = 0


# --- Schemas ---
class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float


class ItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None


class ItemResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float


# --- Routes ---

@app.get("/")
def root():
    return {"message": "Items CRUD API — visit /docs for the interactive UI"}


# CREATE
@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: ItemCreate):
    global counter
    counter += 1
    db[counter] = item.model_dump()
    db[counter]["id"] = counter
    return db[counter]


# READ ALL
@app.get("/items", response_model=list[ItemResponse])
def list_items():
    return list(db.values())


# READ ONE
@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    return db[item_id]


# UPDATE
@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: ItemUpdate):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    updated = item.model_dump(exclude_unset=True)
    db[item_id].update(updated)
    return db[item_id]


# DELETE
@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    del db[item_id]

