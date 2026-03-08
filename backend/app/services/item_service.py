from app.models.item import Item, ItemCreate, ItemList
from app.storage.minio_client import MinioClient


class ItemService:
    def __init__(self, storage: MinioClient) -> None:
        self.storage = storage

    def list_items(self) -> ItemList:
        items = self.storage.get_items()
        return ItemList(items=items)

    def create_item(self, item_in: ItemCreate) -> Item:
        item = Item.model_validate(item_in.model_dump())
        self.storage.save_item(item)
        return item

    def get_item(self, item_id: str) -> dict[str, str] | Item:
        item = self.storage.get_item(item_id)
        if not item:
            return {"error": "not found"}
        return item

    def delete_item(self, item_id: str) -> dict[str, str]:
        success = self.storage.delete_item(item_id)
        if not success:
            return {"status": "error"}
        return {"status": "deleted"}
