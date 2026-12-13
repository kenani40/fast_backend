from app.config.database import get_db_connection


def create_user(name: str, email: str):
    
    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO users (name, email)
        VALUES (%s, %s)
    """

    cursor.execute(query, (name, email))
    connection.commit()

    user_id = cursor.lastrowid

    cursor.close()
    
    connection.close()
    
    return user_id