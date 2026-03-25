import pytest
from utils.helpers import validate_item_structure

class TestItems:
    def test_create_item_minimal(self, api_client, random_seller_id, random_item_name):
        response = api_client.create_item(random_seller_id, random_item_name, 10000)
        assert response.status_code == 200
        data = response.json()
        validate_item_structure(data)
        assert data["sellerId"] == random_seller_id
        assert data["name"] == random_item_name
        assert data["price"] == 10000

    def test_create_item_with_statistics(self, api_client, random_seller_id, random_item_name):
        stats = {"likes": 10, "viewCount": 100, "contacts": 5}
        response = api_client.create_item(random_seller_id, random_item_name, 50000, stats)
        assert response.status_code == 200
        data = response.json()
        assert data["statistics"]["likes"] == 10

    def test_get_item_by_id(self, api_client, random_seller_id, random_item_name):
        create_resp = api_client.create_item(random_seller_id, random_item_name, 10000)
        item_id = create_resp.json()["id"]
        get_resp = api_client.get_item_by_id(item_id)
        assert get_resp.status_code == 200
        items = get_resp.json()
        assert len(items) == 1
        assert items[0]["id"] == item_id

    def test_get_items_by_seller(self, api_client, random_seller_id):
        # Создаём 3 объявления
        for i in range(3):
            api_client.create_item(random_seller_id, f"Item {i}", 10000 + i)
        response = api_client.get_items_by_seller(random_seller_id)
        assert response.status_code == 200
        items = response.json()
        assert len(items) == 3
        for item in items:
            assert item["sellerId"] == random_seller_id

    def test_create_item_missing_seller_id(self, api_client):
        data = {"name": "Test", "price": 100}
        response = api_client.session.post(f"{api_client.base_url}/api/1/item", json=data)
        assert response.status_code == 400

    def test_create_item_empty_name(self, api_client, random_seller_id):
        response = api_client.create_item(random_seller_id, "", 10000)
        assert response.status_code == 400

    def test_create_item_negative_price(self, api_client, random_seller_id, random_item_name):
        response = api_client.create_item(random_seller_id, random_item_name, -100)
        assert response.status_code == 400

    def test_get_nonexistent_item(self, api_client):
        response = api_client.get_item_by_id("nonexistent")
        assert response.status_code == 404

    def test_get_items_by_nonexistent_seller(self, api_client):
        response = api_client.get_items_by_seller(999999999)
        assert response.status_code == 200
        assert response.json() == []

    def test_idempotent_creation(self, api_client, random_seller_id):
        name = "UniqueItem"
        price = 12345
        resp1 = api_client.create_item(random_seller_id, name, price)
        resp2 = api_client.create_item(random_seller_id, name, price)
        assert resp1.status_code == 200
        assert resp2.status_code == 200
        assert resp1.json()["id"] != resp2.json()["id"]