from fastapi import APIRouter
from pydantic import BaseModel

from pydantic import BaseModel

from app.auth.database import users_db
from app.auth.auth import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter()


class RegisterUser(BaseModel):
    username: str
    password: str
    role: str


class LoginUser(BaseModel):
    username: str
    password: str


@router.post("/register")
def register(user: RegisterUser):

    users_db[user.username] = {
        "password": hash_password(user.password),
        "role": user.role
    }

    return {
        "message": "User registered"
    }


@router.post("/login")
def login(user: LoginUser):

    db_user = users_db.get(
        user.username
    )

    if not db_user:

        return {
            "error":
            "User not found"
        }

    if not verify_password(
        user.password,
        db_user["password"]
    ):

        return {
            "error":
            "Invalid password"
        }

    token = create_access_token(
        {
            "sub": user.username,
            "role": db_user["role"]
        }
    )

    return {
        "access_token": token
    }