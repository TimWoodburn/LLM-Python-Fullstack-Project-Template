from unittest.mock import MagicMock

from app.models.item import ItemCreate
from app.services.item_service import ItemService


def test_item_service_create() -> None:
    mock_storage = MagicMock()
    service = ItemService(storage=mock_storage)

    item_in = ItemCreate(name="svc_test", description="desc")
    result = service.create_item(item_in)

    assert result.name == "svc_test"
    mock_storage.save_item.assert_called_once()
