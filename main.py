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

@app.get("/users/{user_id}")
def get_users(user_id:int):
    return{
        "message":user_id
    }