from fastapi import FastAPI
from model import Product

app= FastAPI()

products= [
    Product(id= 1, name= 'Computer', description= 'black', price= 5000, quantity= 30),
    Product(id= 2, name= 'Tablet', description= 'black', price= 3000, quantity= 30),
]

@app.get("/products")
def get_products():
    return products


@app.get("/products/{id}")
def getProductById(id:int):
    for product in products:
        if product.id == id:
            return product

    return "Not products available"

@app.post("/product")
def createProduct(product: Product):
    products.append(product)
    return product

@app.put("/product")
def updateProduct(id:int, product:Product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return "Product updated sucessfully"

    return "No Product found"

@app.delete("/product/{id}")
def deleteProduct(id:int):
    for i in range(len(products)):
            if products[i].id==id:
                del products[i]
                return "Product deleted sucessfully"

    return "No Product found"