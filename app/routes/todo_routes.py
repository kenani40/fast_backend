from fastapi import APIRouter
from app.schemas.todo_schema import TodoUpdate, TodoCreate

from app.controllers.todo_controller import(
    create_new_todo,
    get_user_todos,
    modify_todo,
    remove_todo,
)

router = APIRouter(prefix="/todos", tags=["Todos"])

@router.post("/")
def add_todo(todo: TodoCreate):
    return create_new_todo(todo)

@router.get("/user/{user_id}")
def list_user_todos(user_id: int):
    return get_user_todos(user_id)

@router.put("/{todo_id}")
def edit_todo(todo_id: int,  updates: TodoUpdate):
    return modify_todo(todo_id, updates)

@router.delete("{/todo_id}")
def detele_todo(todo_id: int):
    return remove_todo(todo_id)
   
