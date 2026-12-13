from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()  # Create FastAPI application


# HOME PAGE
@app.get("/")  # Handles requests to the home URL
async def home():
    return {"message": "Welcome to FastAPI"}


# DEFINE ITEM MODEL
class Item(BaseModel):  # Defines the structure of item data
    name: str
    price: float


# TEMPORARY STORAGE
items = {}  # Stores items temporarily in a dictionary


# CREATE
@app.post("/items/")  # POST method is used to create an item
async def create_item(item: Item):
    item_id = len(items) + 1  # Generates a new item ID
    items[item_id] = item  # Stores the item in the dictionary
    return {"id": item_id, "item": item}


# READ ALL ITEMS
@app.get("/items/")  # GET method retrieves all items
async def read_items():
    return items


# READ SINGLE ITEM
@app.get("/items/{item_id}")  # Retrieves an item using its ID
async def read_item(item_id: int):
    if item_id not in items:  # Checks whether the item exists
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "item": items[item_id]}


# UPDATE
@app.put("/items/{item_id}")  # PUT method updates an existing item
async def update_item(item_id: int, item: Item):
    if item_id in items:  # Checks whether the item ID exists
        items[item_id] = item  # Replaces the old item with updated data
        return {"message": "Item updated", "item": item}
    return {"error": "Item not found"}


# DELETE
@app.delete("/items/{item_id}")  # DELETE method removes an item
async def delete_item(item_id: int):
    if item_id in items:  # Checks whether the item exists
        deleted_item = items.pop(item_id)  # Removes and returns the item
        return {"message": "Item deleted", "item": deleted_item}
    return {"error": "Item not found"}

