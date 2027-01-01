from fastapi import FastAPI
from students import get_students
app = FastAPI()
@app.get("/students")
def read_students():
    return get_students()
@app.get("/students/{student_id}")
def read_student(student_id: int):
    students = get_students()
    for student in students:
        if student["id"] == student_id:
            return student
    return {"message": "Student not found"}