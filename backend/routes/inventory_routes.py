from fastapi import APIRouter, HTTPException, Header
from models import InventoryItem
from db import inventory_collection, user_collection
from bson import ObjectId

router = APIRouter(prefix="/inventory", tags=["Inventory"])

@router.post("/add")
def add_item(item: InventoryItem, email: str = Header(...)):
    if not user_collection.find_one({"email": email}):
        raise HTTPException(status_code=401, detail="Unauthorized")

    item_dict = item.model_dump()
    item_dict["created_by"] = email
    result = inventory_collection.insert_one(item_dict)
    return {"message": "Item added", "id": str(result.inserted_id)}

@router.get("/items")
def get_all_items(email: str = Header(...)):
    if not user_collection.find_one({"email": email}):
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    items = list(inventory_collection.find({"created_by": email}))
    # Convert ObjectId to string for JSON serialization
    for item in items:
        item["_id"] = str(item["_id"])
    return {"items": items}

@router.get("/items/{item_id}")
def get_item(item_id: str, email: str = Header(...)):
    if not user_collection.find_one({"email": email}):
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    try:
        item = inventory_collection.find_one({"_id": ObjectId(item_id), "created_by": email})
        if not item:
            raise HTTPException(status_code=404, detail="Item not found")
        
        item["_id"] = str(item["_id"])
        return item
    except:
        raise HTTPException(status_code=400, detail="Invalid item ID")

@router.put("/items/{item_id}")
def update_item(item_id: str, item: InventoryItem, email: str = Header(...)):
    if not user_collection.find_one({"email": email}):
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    try:
        result = inventory_collection.update_one(
            {"_id": ObjectId(item_id), "created_by": email},
            {"$set": item.model_dump()}
        )
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Item not found")
        
        return {"message": "Item updated successfully"}
    except:
        raise HTTPException(status_code=400, detail="Invalid item ID")

@router.delete("/items/{item_id}")
def delete_item(item_id: str, email: str = Header(...)):
    if not user_collection.find_one({"email": email}):
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    try:
        result = inventory_collection.delete_one({"_id": ObjectId(item_id), "created_by": email})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Item not found")
        
        return {"message": "Item deleted successfully"}
    except:
        raise HTTPException(status_code=400, detail="Invalid item ID")
