from fastapi.testclient import TestClient
from app.main import app, products, Product
import pytest

client = TestClient(app)

@pytest.fixture(autouse=True)
def reset_inventory():
    products.clear()
    products.update({
        1: Product(id=1, name='Notebook', quantity=10, price=4.50),
        2: Product(id=2, name='Pen', quantity=20, price=1.25),
    })

def test_health():
    assert client.get('/health').json() == {'status': 'ok'}

def test_list_products():
    response = client.get('/products')
    assert response.status_code == 200
    assert len(response.json()) == 2

def test_get_existing_product():
    response = client.get('/products/1')
    assert response.status_code == 200
    assert response.json()['name'] == 'Notebook'
