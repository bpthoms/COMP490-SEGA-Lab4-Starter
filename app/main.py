"""COMP 490 Lab 4: intentionally defective inventory API.

Educational code: do not use in production.
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="COMP 490 Inventory Audit Lab")

class Product(BaseModel):
    id: int
    name: str
    quantity: int
    price: float

class StockAdjustment(BaseModel):
    change: int

products: dict[int, Product] = {
    1: Product(id=1, name="Notebook", quantity=10, price=4.50),
    2: Product(id=2, name="Pen", quantity=20, price=1.25),
}

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/products')
def list_products():
    return list(products.values())

@app.get('/inventory/value')
def inventory_value():
    return {'total_value': sum(p.price for p in products.values())}  # Defect: ignores quantity

@app.get('/products/{product_id}')
def get_product(product_id: int):
    return products[product_id]  # Defect: missing IDs trigger a server error

@app.post('/products', status_code=201)
def create_product(product: Product):
    products[product.id] = product  # Defect: duplicate IDs overwrite records
    return product

@app.patch('/products/{product_id}/stock')
def adjust_stock(product_id: int, adjustment: StockAdjustment):
    product = products[product_id]
    product.quantity += adjustment.change  # Defect: permits negative inventory
    return product
