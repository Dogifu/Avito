import requests

class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json"
        })

    def create_item(self, seller_id, name, price, statistics=None):
        data = {
            "sellerID": seller_id,
            "name": name,
            "price": price
        }
        if statistics:
            data["statistics"] = statistics
        response = self.session.post(f"{self.base_url}/api/1/item", json=data)
        return response

    def get_item_by_id(self, item_id):
        return self.session.get(f"{self.base_url}/api/1/item/{item_id}")

    def get_items_by_seller(self, seller_id):
        return self.session.get(f"{self.base_url}/api/1/{seller_id}/item")

    def get_statistic_by_id(self, item_id):
        return self.session.get(f"{self.base_url}/api/2/statistic/{item_id}")