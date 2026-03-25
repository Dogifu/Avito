import pytest
import random
from faker import Faker
from utils.api_client import ApiClient

fake = Faker()

@pytest.fixture(scope="session")
def api_client():
    base_url = "https://qa-internship.avito.com"
    return ApiClient(base_url)

@pytest.fixture
def random_seller_id():
    return random.randint(111111, 999999)

@pytest.fixture
def random_item_name():
    return fake.word() + " " + fake.word()