from fastapi import APIRouter, HTTPException
from services import CSVService   # ✅ fixed

router = APIRouter()

service = CSVService("data/students_complete.csv")

@router.get("/data")
def get_all_data():
    return service.get_all_data()

@router.get("/data/{student_id}")
def get_data_by_id(student_id: int):
    data = service.get_by_id(student_id)
    if not data:
        raise HTTPException(status_code=404, detail="Student not found")
    return data

@router.get("/search/")
def search(name: str):
    return service.search(name)

@router.get("/paginate/")
def paginate(skip: int = 0, limit: int = 10):
    return service.paginate(skip, limit)