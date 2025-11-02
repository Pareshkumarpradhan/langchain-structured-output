from pydantic import BaseModel, Field
from typing import Optional


class Student(BaseModel):
    name: str = 'paresh'
    age: Optional[int] = None
    cgpa: float = Field( gt=0.0, lt=10)
   


new_student ={'age': 22, 'cgpa': 8.5}

student = Student(**new_student)

print(student)