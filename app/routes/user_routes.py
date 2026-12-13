from fastapi import APIRouter
from app.schemas.user_schema import UserCreate
from app.controllers.user_controller import create_new_user


router = APIRouter()


@router.post("/users")
def create_user(user: UserCreate):
    return create_new_user(user.name, user.email)