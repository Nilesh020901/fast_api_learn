from fastapi import APIRouter
from app.database import db
from app.models.user import UserCreate
from app.security import hash_password

user_router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@user_router.post("/")
def create_user(user: UserCreate):
    existing_user = db.users.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    user_dict = user.dict()
    user_dict["password"] = hash_password(user_dict["password"])
    db.users.insert_one(user_dict)
    return {"message": "User Created Succesfully"}

@user_router.get("/")
def get_users():
    users = []

    for user in db.users.find():
        user["_id"] = str(user["_id"])
        user.pop("password")
        users.append(user)

    return {"users": users}