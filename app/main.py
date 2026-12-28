from fastapi import FastAPI
from app.students import get_students

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API running"}

@app.get("/students")
def read_students():
    return get_students()