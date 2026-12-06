from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model import Product
from database import sessionLocal, engine
import database_models
from sqlalchemy.orm import Session

app= FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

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
def getProductById(id:int, db: Session= Depends(get_db)):
    product= db.query(database_models.Product).filter(database_models.Product.id == id).first()

    if product:
        return product
    return "No Product found"

   

@app.post("/products")
def createProduct(product: Product, db: Session=Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def updateProduct(id:int, product:Product, db: Session=Depends(get_db)):
    product1= db.query(database_models.Product).filter(database_models.Product.id == id).first()

    if product1:
        for key, value in product.model_dump().items():
            setattr(product1, key, value)
        db.commit()
        return product1
    else:
        return "No Product found"

@app.delete("/products/{id}")
def deleteProduct(id:int, db: Session=Depends(get_db)):
    product1= db.query(database_models.Product).filter(database_models.Product.id == id).first()

    if product1:
        db.delete(product1)
        db.commit()
        return "Product deleted successfully"
    else:
        return "No Product found"