from fastapi import FastAPI, HTTPException, status
from app.model.user import User
from app.config.database import users
from bson import ObjectId

app = FastAPI()

def user_serializer(user):
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "age": user["age"],
    }

@app.get("/")
def root():
    return "Welcome to fastapi"

@app.post("/users")
def create_user(user: User):
    if users.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="Email already exists")

    result = users.insert_one(user.model_dump())
    return {"id": str(result.inserted_id)}

@app.get("/users")
def get_All_user():

    existsUser = users.find()

    if not existsUser: 
        raise HTTPException(status.HTTP_404_NOT_FOUND, detail="user not found ")

    return [user_serializer(u) for u in existsUser]