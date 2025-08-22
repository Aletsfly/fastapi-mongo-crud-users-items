from fastapi import APIRouter, Body, Depends, HTTPException, status
from bson import ObjectId

from database import get_item_collection, item_helper
from models import ItemSchema, UpdateItemSchema
from auth.auth_bearer import JWTBearer

router = APIRouter()
item_collection = get_item_collection()

# Proteger todas las rutas de este router con JWT
auth_dependency = Depends(JWTBearer())

@router.post("/", response_description="Add new item", response_model=ItemSchema, status_code=status.HTTP_201_CREATED, dependencies=[auth_dependency])
async def create_item(item: ItemSchema = Body(...)):
    """Crea un nuevo item en la base de datos."""
    new_item = await item_collection.insert_one(item.dict())
    created_item = await item_collection.find_one({"_id": new_item.inserted_id})
    return item_helper(created_item)

@router.get("/", response_description="List all items")
async def get_items():
    """Obtiene todos los items. Esta ruta es pública."""
    items = []
    async for item in item_collection.find():
        items.append(item_helper(item))
    return items

@router.get("/{id}", response_description="Get a single item")
async def get_item(id: str):
    """Obtiene un item por su ID. Esta ruta es pública."""
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail=f"Invalid ObjectId: {id}")
        
    item = await item_collection.find_one({"_id": ObjectId(id)})
    if item:
        return item_helper(item)
    raise HTTPException(status_code=404, detail=f"Item with ID {id} not found")

@router.put("/{id}", response_description="Update an item", dependencies=[auth_dependency])
async def update_item(id: str, item_data: UpdateItemSchema = Body(...)):
    """Actualiza un item existente."""
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail=f"Invalid ObjectId: {id}")

    # Filtra los campos que no son None para no sobreescribir con valores nulos
    update_data = {k: v for k, v in item_data.dict().items() if v is not None}

    if len(update_data) >= 1:
        update_result = await item_collection.update_one(
            {"_id": ObjectId(id)}, {"$set": update_data}
        )
        if update_result.modified_count == 1:
            if (
                updated_item := await item_collection.find_one({"_id": ObjectId(id)})
            ) is not None:
                return item_helper(updated_item)

    if (
        existing_item := await item_collection.find_one({"_id": ObjectId(id)})
    ) is not None:
        return item_helper(existing_item)

    raise HTTPException(status_code=404, detail=f"Item with ID {id} not found")

@router.delete("/{id}", response_description="Delete an item", dependencies=[auth_dependency])
async def delete_item(id: str):
    """Elimina un item de la base de datos."""
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail=f"Invalid ObjectId: {id}")

    delete_result = await item_collection.delete_one({"_id": ObjectId(id)})

    if delete_result.deleted_count == 1:
        return {"message": f"Item with ID {id} successfully deleted"}
    
    raise HTTPException(status_code=404, detail=f"Item with ID {id} not found")
