class TestE2E:
    def test_full_item_lifecycle(self, api_client, random_seller_id, random_item_name):
        # 1. Создание
        create_resp = api_client.create_item(random_seller_id, random_item_name, 10000)
        assert create_resp.status_code == 200
        item_data = create_resp.json()
        item_id = item_data["id"]
        # 2. Получение по ID
        get_resp = api_client.get_item_by_id(item_id)
        assert get_resp.status_code == 200
        assert get_resp.json()[0]["id"] == item_id
        # 3. Статистика
        stat_resp = api_client.get_statistic_by_id(item_id)
        assert stat_resp.status_code == 200
        # 4. Получение по sellerID
        seller_resp = api_client.get_items_by_seller(random_seller_id)
        assert seller_resp.status_code == 200
        items = seller_resp.json()
        assert any(item["id"] == item_id for item in items)

    def test_multiple_items_for_seller(self, api_client, random_seller_id):
        created_ids = []
        for i in range(5):
            resp = api_client.create_item(random_seller_id, f"Item {i}", 1000 + i)
            created_ids.append(resp.json()["id"])
        resp = api_client.get_items_by_seller(random_seller_id)
        assert len(resp.json()) == 5
        returned_ids = [item["id"] for item in resp.json()]
        assert sorted(created_ids) == sorted(returned_ids)