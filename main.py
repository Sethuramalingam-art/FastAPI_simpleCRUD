from fastapi import Depends, FastAPI
from model import Product
from database import sessionLocal, engine
import database_models
from sqlalchemy.orm import Session
app= FastAPI()

database_models.Base.metadata.create_all(bind=engine)



products= [
    Product(id= 1, name= 'Computer', description= 'black', price= 5000, quantity= 30),
    Product(id= 2, name= 'Tablet', description= 'black', price= 3000, quantity= 30),
]

def get_db():
    try:
        db_session = sessionLocal()
        yield db_session
    finally:
        db_session.close()

def init_db():
    db=sessionLocal()

    count=db.query(database_models.Product).count()

    if count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

    db.commit()

init_db()

@app.get("/products")
def get_products(db: Session= Depends(get_db)):
    return db.query(database_models.Product).all()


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