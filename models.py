from pydantic import BaseModel
from typing import Optional

class Student(BaseModel):
    StudentID: int
    Name: Optional[str]
    Gender: Optional[str]
    MathScore: Optional[float]
    ReadingScore: Optional[float]
    WritingScore: Optional[float]