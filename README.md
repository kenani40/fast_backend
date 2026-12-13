# FastAPI 

A clean, modular REST API built with **FastAPI** and **MySQL** using a layered MVC-inspired architecture. It provides user management and full CRUD (Create, Read, Update, Delete) operations for user-scoped To-Do tasks.

---

## Project Architecture

This project follows a **4-Layer Separation of Concerns** pattern so that routing, data validation, business logic, and raw SQL queries remain isolated and easy to maintain:

```text
fastBnd/
├── app/
│   ├── config/
│   │   └── database.py          # MySQL connection factory (get_db_connection)
│   ├── controllers/
│   │   ├── user_controller.py   # Business logic & HTTP exception handling for users
│   │   └── todo_controller.py   # Business logic & validation for to-do items
│   ├── models/
│   │   ├── user_model.py        # Raw SQL queries for the `users` table
│   │   └── todo_model.py        # Raw SQL queries for the `todos` table
│   ├── routes/
│   │   ├── user_routes.py       # API endpoints for `/users`
│   │   └── todo_routes.py       # API endpoints for `/todos`
│   ├── schemas/
│   │   ├── user_schema.py       # Pydantic request/response models for users
│   │   └── todo_schema.py       # Pydantic request/response models for to-dos
│   └── main.py                  # FastAPI application entry point & router registration
├── .env                         # Environment variables (DB credentials)
└── README.md                    # Project documentation
```

### Request Lifecycle Flow
1. **Entry Point (`app/main.py`)**: Receives incoming HTTP requests and delegates them to registered routers (`user_router`, `todo_router`).
2. **Routes (`app/routes/`)**: Matches the URL path and HTTP method (`GET`, `POST`, `PUT`, `DELETE`).
3. **Schemas (`app/schemas/`)**: Validates incoming JSON payloads via **Pydantic** before passing data deeper into the app.
4. **Controllers (`app/controllers/`)**: Executes application logic (e.g., verifying a task exists or raising `404 Not Found` errors).
5. **Models (`app/models/`)**: Opens a connection via `config/database.py`, executes parameterized SQL queries (`%s`), commits transactions, and closes cursors safely.

---

## Database Schema

Ensure your MySQL server has the following two tables created:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE todos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    is_completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

---

## Getting Started (Clone & Run Locally)

### Prerequisites
* **Python 3.10+** (Anaconda / Miniconda recommended)
* **MySQL Server** (running locally via XAMPP, WAMP, MySQL Workbench, or Docker)
* **Git**

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd fastBnd
```

### 2. Create & Activate a Conda Environment
```bash
conda create -n fastbnd_env python=3.12 -y
conda activate fastbnd_env
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn mysql-connector-python python-dotenv pydantic
```

### 4. Configure Environment Variables
Create or update the `.env` file in the root `fastBnd/` directory with your local MySQL credentials:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name
```

### 5. Run the Development Server
Start the Uvicorn server with auto-reload enabled:

```bash
uvicorn app.main:app --reload
```

The API will be live at **`http://127.0.0.1:8000`**.

---

## Interactive API Documentation

FastAPI automatically generates interactive documentation where you can test every endpoint directly in your browser:

* **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

### Available Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check confirming the server is running |
| `POST` | `/users` | Register a new user (`name`, `email`) |
| `POST` | `/todos/` | Create a new to-do item for a `user_id` |
| `GET` | `/todos/user/{user_id}` | Fetch all to-do items belonging to a specific user |
| `PUT` | `/todos/{todo_id}` | Update a task's `title`, `description`, or `is_completed` status |
| `DELETE` | `/todos/{todo_id}` | Delete a specific to-do item |