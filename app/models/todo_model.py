from app.config.database import get_db_connection

def insert_todo(user_id: int, title: str, description: str|None):
    connection = get_db_connection()
    cursor = connection.cursor()
    query =""" 
      INSERT INTO todos(user_id, title, description)
      VALUES (%s, %s, %s)
    """
    cursor.execute(query,(user_id, title, description))
    connection.commit()
    todo_id = cursor.lastrowid
    cursor.close()
    connection.close()
    return todo_id

def select_todos_by_user(user_id: int):
    connection =get_db_connection()
    cursor = connection.cursor(dictionary = True)
    query = """
    SELECT * FROM todos
    WHERE user_id = %s 
    ORDER BY created_at DESC
    """
    cursor.execute(query,(user_id,))
    todos = cursor.fetchall()
    cursor.close()
    connection.close()
    return todos

def select_todo_by_id(todo_id: int):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary = True)
    query = """
    SELECT * FROM todos
    WHERE id = %s
    """
    cursor.execute(query,(todo_id,))
    todo = cursor.fetchone()
    cursor.close()
    connection.close()
    return todo

def update_todo_by_id(todo_id: int, title: str, description: str | None, is_completed: bool):
    connection = get_db_connection()
    cursor = connection.cursor()
    query = """
        UPDATE todos
        SET title = %s, description = %s, is_completed = %s
        WHERE id = %s
    """
    cursor.execute(query, (title, description, is_completed, todo_id))
    connection.commit()
    cursor.close()
    connection.close()
    
def delete_todo_by_id(todo_id: int):
    connection = get_db_connection()
    cursor = connection.cursor()
    query ="DELETE FROM todos WHERE id = %s"
    cursor.execute(query, (todo_id,))
    connection.commit()
    affected_rows = cursor.rowcount
    cursor.close()
    connection.close()
    return affected_rows > 0        

    
