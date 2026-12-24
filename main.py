from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

# PUT /users/101/?notify=true [this is path&query]
# {
#     #this is body
# }

users=[]
class User(BaseModel):
    name:str
    age:int

#create user
@app.post("/users")
def create_user(user:User):
    users.append(user)
    return{
        "message":"User Created",
        "data":user
    }

#update data
@app.put("/users/{user_id}")
def update_user(user_id:int,user:User,notify:bool=False):
    if user_id<len(users):
        users[user_id]=user
        return{
            "message":"User updated",
            "notify":notify
        }
    return{
        "error":"User not found"
    }