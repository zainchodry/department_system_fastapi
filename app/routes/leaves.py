from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.utils.jwt_handler import get_db, get_current_user, require_role
from app.models.leave import Leave
from app.models.employee import Employee
from app.schemas.leave import LeaveCreate

router = APIRouter(prefix="/leaves", tags=["Leaves"])

@router.post("/")
def apply_leave(data: LeaveCreate, user=Depends(get_current_user), db=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.user_id==user.id).first()
    leave = Leave(**data.dict(), employee_id=emp.id, status="pending")
    db.add(leave)
    db.commit()
    return {"message": "Leave requested"}

@router.put("/{id}/approve", dependencies=[Depends(require_role("manager"))])
def approve_leave(id: int, db=Depends(get_db)):
    leave = db.get(Leave, id)
    leave.status = "approved"
    db.commit()
    return {"message": "Approved"}

@router.put("/{id}/reject", dependencies=[Depends(require_role("manager"))])
def reject_leave(id: int, db=Depends(get_db)):
    leave = db.get(Leave, id)
    leave.status = "rejected"
    db.commit()
    return {"message": "Rejected"}

@router.get("/me")
def my_leaves(user=Depends(get_current_user), db=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.user_id==user.id).first()
    return db.query(Leave).filter(Leave.employee_id==emp.id).all()
