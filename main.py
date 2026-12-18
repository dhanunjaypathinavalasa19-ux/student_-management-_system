from fastapi import FastAPI

app = FastAPI()

student = {"name": "John", "age": 21, "course": "Python"}

@app.get("/student")
def get_student():
    return student

@app.post("/student")
def add_student():
    return {"message": "Student added successfully"}

@app.put("/student")
def update_student():
    student["age"] = 22
    return {"message": "Student updated successfully", "student": student}

@app.delete("/student")
def delete_student():
    return {"message": "Student deleted successfully"}
