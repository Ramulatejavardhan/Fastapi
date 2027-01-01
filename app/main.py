from fastapi import FastAPI
from students import get_students
app = FastAPI()
@app.get("/students")
def read_students():
    return get_students()
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {"student_id": student_id}
