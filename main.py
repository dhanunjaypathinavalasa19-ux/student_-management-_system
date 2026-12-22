from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

students = {}

@app.get("/students")
def get_students():
    return students

@app.post("/students/{student_id}")
def add_student(student_id: int, name: str, age: int, course: str):
    if student_id in students:
        return {"message": "Student already exists"}
    students[student_id] = {"name": name, "age": age, "course": course}
    return {"message": "Student added successfully"}

@app.get("/students/{student_id}")
def search_student(student_id: int):
    if student_id in students:
        return students[student_id]
    return {"message": "Student not found"}

@app.put("/students/{student_id}")
def update_student(student_id: int, name: str, age: int, course: str):
    if student_id in students:
        students[student_id] = {"name": name, "age": age, "course": course}
        return {"message": "Student updated successfully"}
    return {"message": "Student not found"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id in students:
        del students[student_id]
        return {"message": "Student deleted successfully"}
    return {"message": "Student not found"}
