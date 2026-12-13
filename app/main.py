from fastapi import FastAPI
from app.routes.user_routes import router as user_router
from app.routes.todo_routes import router as todo_router

app = FastAPI()

@app.get("/")

def home():
    return {"message": "FastAPI server is running!"}

app.include_router(user_router)
app.include_router(todo_router)