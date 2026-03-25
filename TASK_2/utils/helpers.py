import json

def validate_item_structure(item):
    """Проверяет структуру объявления"""
    required_fields = ["id", "sellerId", "name", "price", "createdAt"]
    for field in required_fields:
        assert field in item, f"Missing field: {field}"
    assert isinstance(item["sellerId"], int)
    assert isinstance(item["name"], str)
    assert isinstance(item["price"], int)

def validate_statistic_structure(stat):
    """Проверяет структуру статистики"""
    required_fields = ["likes", "viewCount", "contacts"]
    for field in required_fields:
        assert field in stat, f"Missing field: {field}"
    assert isinstance(stat["likes"], int)
    assert isinstance(stat["viewCount"], int)
    assert isinstance(stat["contacts"], int)