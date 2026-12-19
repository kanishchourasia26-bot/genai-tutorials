from pydantic import BaseModel, EmailStr
from typing import Optional

class Student(BaseModel):
    name: str
    age: Optional[int] = None
    email: str

new_student = {'name': 'nitish', 'email': 'hellboykan@gmail.com'}
student_obj = Student(**new_student)
print(student_obj)