from app.models.user_model import create_user


def create_new_user(name: str, email: str):
    user_id = create_user(name, email)

    return {
        "message": "User created successfully",
        "user_id": user_id
    }