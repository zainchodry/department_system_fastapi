from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.jwt_handler import *
from app.models.department import Department
from app.schemas.department import DepartmentCreate

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.post("/", dependencies=[Depends(require_role("admin"))])
def create_department(data: DepartmentCreate, db: Session = Depends(get_db)):
    dep = Department(**data.dict(), status="pending")
    db.add(dep)
    db.commit()
    return dep

@router.get("/")
def list_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@router.put("/{id}/approve", dependencies=[Depends(require_role("admin"))])
def approve_department(id: int, db: Session = Depends(get_db)):
    dep = db.get(Department, id)
    if not dep:
        raise HTTPException(404, "Not found")
    dep.status = "approved"
    db.commit()
    return {"message": "Department approved"}

@router.put("/{id}/block", dependencies=[Depends(require_role("admin"))])
def block_department(id: int, db: Session = Depends(get_db)):
    dep = db.get(Department, id)
    dep.status = "blocked"
    db.commit()
    return {"message": "Department blocked"}
