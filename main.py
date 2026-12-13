from fastapi import FastAPI, HTTPException
from DB import DAL
from schema import Product

inventory_system = FastAPI()


@inventory_system.get("/products")
def get_all_products():
    return DAL.select_all_products()


@inventory_system.get("/products/{product_id}")
def get_product_by_id(product_id: int):
    return DAL.select_prooduct_by_id(product_id)


@inventory_system.post("/products", status_code=201)
def create_product(product: Product):
    return DAL.add_product(product.model_dump())


@inventory_system.put("/products/{product_id}")
def put_product(product_id: int, product: Product):
    res = DAL.update_product(product_id, product.model_dump())
    return res


@inventory_system.delete("/products/{product_id}")
def delete_product_by_id(product_id: int):
    res = DAL.delete_product(product_id)
    return res


if __name__ == "__main__":
    DAL.create_table()