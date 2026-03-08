import uuid

from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    name: str = Field(..., description="The name of the item")
    description: str = Field(..., description="A detailed description")

class Item(ItemCreate):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))

class ItemList(BaseModel):
    items: list[Item]
