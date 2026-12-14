
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello Theng Leang Eng"
    }

@app.get("/")
def create_root(name: str, age: int):
    return {
        "message": f"Hello {name}, you are {age}!"
    }
