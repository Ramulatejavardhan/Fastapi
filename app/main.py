from fastapi import FastAPI
from students import get_students
app = FastAPI()
@app.get("/students")
def read_students():
    return get_students()