from fastapi import HTTPException
from app.models.todo_model import(
    insert_todo, 
    select_todos_by_user,
    select_todo_by_id,
    update_todo_by_id,
    delete_todo_by_id,
    )

from app.schemas.todo_schema import TodoCreate, TodoUpdate

def create_new_todo(todo: TodoCreate):
    todo_id = insert_todo(todo.user_id, todo.title, todo.description)
    return {"message" : "Todo Created", "id" : todo_id}

def get_user_todos(user_id: int):
    todos =  select_todos_by_user(user_id)
    return todos

def modify_todo(todo_id:int, updates: TodoUpdate):
    existing_todo = select_todo_by_id(todo_id)
    if not existing_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    new_title = updates.title if updates.title is not None else existing_todo["title"]
    new_desc = updates.description if updates.description is not None else existing_todo["description"]
    new_status = updates.is_completed if updates.is_completed is not None else existing_todo["is_completed"]
    update_todo_by_id(todo_id, new_title, new_desc, new_status)
    todo = select_todo_by_id(todo_id)
    return todo

def remove_todo(todo_id: int):
    deleted = delete_todo_by_id(todo_id)
    if not deleted:
        raise HTTPException(status_code=404, detail= "Todo not found")
    return {"message":"Todo deleted successfully"}
    
    
    
    
    
        