"""
Sửa endpoint từ /student thành /students để đúng với yêu cầu lấy danh sách sinh viên.
"""
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students