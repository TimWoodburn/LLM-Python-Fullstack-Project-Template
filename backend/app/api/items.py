from fastapi import APIRouter, Depends, HTTPException

from app.models.item import Item, ItemCreate, ItemList
from app.services.item_service import ItemService
from app.storage.minio_client import MinioClient

router = APIRouter(prefix="/api/v1/items", tags=["items"])

def get_item_service() -> ItemService:
    return ItemService(storage=MinioClient())

@router.get("", response_model=ItemList)
def list_items(service: ItemService = Depends(get_item_service)) -> ItemList:
    return service.list_items()

@router.post("", response_model=Item, status_code=201)
def create_item(item_in: ItemCreate, service: ItemService = Depends(get_item_service)) -> Item:
    return service.create_item(item_in)

@router.get("/{item_id}", response_model=Item)
def get_item(item_id: str, service: ItemService = Depends(get_item_service)) -> Item:
    result = service.get_item(item_id)
    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=404, detail="Item not found")
    # type hint override since FastAPI handles Pydantic models automatically and we checked dict above.
    return result # type: ignore

@router.delete("/{item_id}")
def delete_item(item_id: str, service: ItemService = Depends(get_item_service)) -> dict[str, str]:
    result = service.delete_item(item_id)
    if "error" in result.get("status", ""):
        raise HTTPException(status_code=500, detail="Failed to delete item")
    return result
