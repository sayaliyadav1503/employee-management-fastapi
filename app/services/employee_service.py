from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate

def create_employee(db: Session, emp: EmployeeCreate):
    new_emp = Employee(
        name=emp.name,
        email=emp.email,
        department=emp.department
    )
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp


def get_all_employees(db: Session):
    return db.query(Employee).all()


def get_employee_by_id(db: Session, emp_id: int):
    return db.query(Employee).filter(Employee.id == emp_id).first()


def update_employee(db: Session, emp_id: int, emp_data: EmployeeCreate):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()

    if not emp:
        return None

    emp.name = emp_data.name
    emp.email = emp_data.email
    emp.department = emp_data.department

    db.commit()
    db.refresh(emp)
    return emp


def delete_employee(db: Session, emp_id: int):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()

    if not emp:
        return None

    db.delete(emp)
    db.commit()
    return emp