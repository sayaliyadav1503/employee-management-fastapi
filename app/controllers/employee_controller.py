from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services import employee_service
from app.schemas.employee import EmployeeCreate, EmployeeResponse
from app.utils.dependencies import get_db
from app.utils.auth_dependency import get_current_user

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
    dependencies=[Depends(get_current_user)]   # 🔥 ADD THIS
)


@router.post("/", response_model=EmployeeResponse)
def create(emp: EmployeeCreate, db: Session = Depends(get_db)):
    return employee_service.create_employee(db, emp)


@router.get("/")
def get_all_employees(
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    return employee_service.get_all_employees(db)


@router.get("/{emp_id}", response_model=EmployeeResponse)
def get_by_id(emp_id: int, db: Session = Depends(get_db)):
    emp = employee_service.get_employee_by_id(db, emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp


@router.put("/{emp_id}", response_model=EmployeeResponse)
def update(emp_id: int, emp: EmployeeCreate, db: Session = Depends(get_db)):
    updated = employee_service.update_employee(db, emp_id, emp)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated


@router.delete("/{emp_id}")
def delete(emp_id: int, db: Session = Depends(get_db)):
    deleted = employee_service.delete_employee(db, emp_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted successfully"}