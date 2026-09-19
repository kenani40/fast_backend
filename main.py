from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "FastAPI server is running!"}


@app.get("/hello")
def hello():
    return {"message": "Hello from FastAPI!"}