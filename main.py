from fastapi import FastAPI

app = FastAPI()

#home Route
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

#optional parameter
@app.get("/users")
def get_users(name:str=None):
    return{
        "Name":name
    }

# default value
@app.get("/products")
def get_products(limit:int=10):
    return{
        "Limit":limit
    }

#multiple value
@app.get("/items")
def get_items(name:str=None,price:int=0):
    return{
        "name":name,
        "price":price
    }