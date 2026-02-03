from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.jwt_handler import get_db, get_current_user
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate
from sqlalchemy.orm import Session

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.post("/")
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    emp = Employee(**data.dict())
    db.add(emp)
    db.commit()
    return emp

@router.get("/")
def list_employees(db: Session = Depends(get_db)):
    return db.query(Employee).all()

@router.get("/me")
def my_employee(user=Depends(get_current_user), db:Session=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.user_id == user.id).first()
    if not emp:
        raise HTTPException(404, "Employee record not found")
    return emp
