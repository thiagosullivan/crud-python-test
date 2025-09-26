from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel
import string
import random

app = FastAPI()

PRODUCTS = [
    {
        "id": "1",
        "name": "Smartphone",
        "description": "Um telefone inteligente",
        "price": 1999.99,   
        "stock": True,
    },
    {
        "id": "2",
        "name": "Notebook 2",
        "description": "Um computador portátil",
        "price": 3999.99,
        "stock": False,
    },
    {
        "id": "3",
        "name": "Notebook 3",
        "description": "Um computador portátil",
        "price": 3999.99,
        "stock": False,
    },
]


class Product(BaseModel):
    """Classe de produto"""

    name: str
    description: Optional[str] = None
    price: float
    stock: Optional[bool] = True

def generate_short_id(length=3):
    characters = string.ascii_uppercase + string.digits
    used_ids = {p["id"] for p in PRODUCTS}
    
    while True:
        short_id = ''.join(random.choices(characters, k=length))
        if short_id not in used_ids:
            return short_id


@app.get("/products", tags=["Produtos"])
def get_products() -> list:
    """Listar produtos"""
    return PRODUCTS

@app.get("/products/{product_id}", tags=["Produtos"])
def get_product_by_id(product_id: str) -> dict:
    """Listar produtos pelo ID"""
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product
    return {}

@app.post("/products", tags=["Produtos"])
def create_product(product: Product) -> dict:
    """Criar produto"""
    product = product.model_dump()
    product["id"] = generate_short_id()
    PRODUCTS.append(product)
    return product

@app.put("/products/{product_id}", tags=["Produtos"])
def update_product(product_id: str, product: Product) -> dict:
    """Atualizar produto"""
    for index, prod in enumerate(PRODUCTS):
        if prod["id"] == product_id:
            updated_product = {**prod, **product.model_dump()}
            updated_product["id"] = product_id
            PRODUCTS[index] = updated_product
            return updated_product
    return {"error": "Product not found"}

@app.delete("/products/{product_id}", tags=["Produtos"])
def remove_product(product_id: str) -> dict:
    """Remover produto"""
    for index, prod in enumerate(PRODUCTS):
        if prod["id"] == product_id:
            PRODUCTS.pop(index)
            return {"message": "Produto removido com sucesso"}
    return {}