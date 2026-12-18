
from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def get_student():
  return{"student":"John Doe","age":20,"major":"Computer Science"}

@app.post("/student")
def post_student():
    return{"message":"Student data received successfully."}

@app.delete("/student")
def delete_student():
    return{"message":"Student data deleted successfully."}

