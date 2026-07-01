from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field, validator
from typing import List

app = FastAPI()

# Giả lập database
db_emails = ["existing@gmail.com"]

class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., gt=0)
    course: str
    phone: str

    @validator('email')
    def email_must_not_exist(cls, v):
        if v in db_emails:
            raise ValueError("Email đã tồn tại trong hệ thống")
        return v

@app.post("/students", status_code=201)
def create_student(student: Student):
    # Thêm logic lưu vào DB ở đây
    db_emails.append(student.email)
    return {"message": "Đăng ký thành công", "data": student}