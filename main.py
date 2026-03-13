from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Wireless Mouse", "price": 799, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "USB Hub", "price": 799, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Pen Set", "price": 49, "category": "Stationery", "in_stock": True}
]
#qst1
@app.get("/products")
def get_products():
    return products


@app.post("/products")
def add_product(product: dict):

    for p in products:
        if p["name"] == product["name"]:
            raise HTTPException(status_code=400, detail="Duplicate product")

    new_id = len(products) + 1
    product["id"] = new_id
    products.append(product)

    return {"message": "Product added", "product": product}
#qstn2
@app.put("/products/{product_id}")
def update_product(product_id: int, price: int = None, in_stock: bool = None):

    for product in products:
        if product["id"] == product_id:

            if in_stock is not None:
                product["in_stock"] = in_stock

            if price is not None:
                product["price"] = price

            return {"message": "Product updated", "product": product}

    raise HTTPException(status_code=404, detail="Product not found")
#qstn3
from fastapi import HTTPException

@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": f"Product '{product['name']}' deleted"}

    raise HTTPException(status_code=404, detail="Product not found")
#qstn5
@app.post("/products")
def add_product(product: dict):
    for p in products:
        if p["name"] == product["name"]:
            raise HTTPException(status_code=400, detail="Duplicate product name")
    product["id"] = len(products) + 1
    products.append(product)
    return {"message": "Product added", "product": product}


@app.get("/products")
def get_products():
    return products


@app.put("/products/{product_id}")
def update_product(product_id: int, price: int = None):
    for product in products:
        if product["id"] == product_id:
            if price is not None:
                product["price"] = price
            return {"message": "Product updated", "product": product}
    raise HTTPException(status_code=404, detail="Product not found")


@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Product deleted"}
    raise HTTPException(status_code=404, detail="Product not found")
#qstn5

@app.get("/products/audit")
def audit_products():
    total_products = len(products)

    in_stock_products = [p for p in products if p["in_stock"]]
    in_stock_count = len(in_stock_products)

    out_of_stock_names = [p["name"] for p in products if not p["in_stock"]]

    total_stock_value = sum(p["price"] * 10 for p in in_stock_products)

    most_expensive = max(products, key=lambda x: x["price"])

    return {
        "total_products": total_products,
        "in_stock_count": in_stock_count,
        "out_of_stock_names": out_of_stock_names,
        "total_stock_value": total_stock_value,
        "most_expensive": {
            "name": most_expensive["name"],
            "price": most_expensive["price"]
        }
    }
