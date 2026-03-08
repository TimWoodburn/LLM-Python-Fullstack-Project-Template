from fastapi.testclient import TestClient


def test_items_crud(client: TestClient) -> None:
    # 1. List items
    res = client.get("/api/v1/items")
    assert res.status_code == 200
    assert "items" in res.json()

    # 2. Create item
    res = client.post("/api/v1/items", json={"name": "test_item", "description": "desc"})
    assert res.status_code == 201
    item_id = res.json()["id"]

    # 3. Get item
    res = client.get(f"/api/v1/items/{item_id}")
    assert res.status_code == 200
    assert res.json()["name"] == "test_item"

    # 4. Delete item
    res = client.delete(f"/api/v1/items/{item_id}")
    assert res.status_code == 200

    # 5. Get item again (should be 404)
    res = client.get(f"/api/v1/items/{item_id}")
    assert res.status_code == 404
