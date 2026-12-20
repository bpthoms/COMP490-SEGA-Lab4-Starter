import pytest
from app.main import products, Product


@pytest.fixture(autouse=True)
def reset_inventory():
    products.clear()
    products.update({
        1: Product(
            id=1,
            name="Notebook",
            quantity=10,
            price=4.50
        ),
        2: Product(
            id=2,
            name="Pen",
            quantity=20,
            price=1.25
        ),
    })
