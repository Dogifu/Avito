import pytest
from utils.helpers import validate_statistic_structure

class TestStatistic:
    def test_get_statistic_for_new_item(self, api_client, random_seller_id, random_item_name):
        create_resp = api_client.create_item(random_seller_id, random_item_name, 10000)
        item_id = create_resp.json()["id"]
        stat_resp = api_client.get_statistic_by_id(item_id)
        assert stat_resp.status_code == 200
        stats = stat_resp.json()
        validate_statistic_structure(stats)

    def test_get_statistic_for_nonexistent_item(self, api_client):
        response = api_client.get_statistic_by_id("nonexistent")
        assert response.status_code == 404

    def test_statistic_returns_zero_for_new_item(self, api_client, random_seller_id, random_item_name):
        create_resp = api_client.create_item(random_seller_id, random_item_name, 10000)
        item_id = create_resp.json()["id"]
        stat_resp = api_client.get_statistic_by_id(item_id)
        stats = stat_resp.json()
        assert stats["likes"] == 0
        assert stats["viewCount"] == 0
        assert stats["contacts"] == 0