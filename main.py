from fastapi import FastAPI

app = FastAPI()

#home Route
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}

#About Route
@app.get("/about")
def about():
    return{
        "message":"This is about page"
    }

#users
@app.get("/users")
def users():
    return{
        "users":["rohan","sohan"]
    }