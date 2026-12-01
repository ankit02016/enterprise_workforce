from fastapi import APIRouter, status

from backend_fastapi.schemas.employee import EmployeeCreate

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.get("/")
async def get_employees():
    return {"message": "Employees list fetched successfully", "data": []}


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_employee(employee: EmployeeCreate):
    return {"message": "Employee created successfully", "data": employee}
