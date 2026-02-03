from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date, datetime
from app.utils.jwt_handler import get_db, get_current_user
from app.models.attendance import Attendance
from app.models.employee import Employee

router = APIRouter(prefix="/attendance", tags=["Attendance"])

@router.post("/check-in")
def check_in(user=Depends(get_current_user), db=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.user_id == user.id).first()
    today = date.today()

    if db.query(Attendance).filter(Attendance.employee_id==emp.id, Attendance.date==today).first():
        raise HTTPException(400, "Already checked in today")

    att = Attendance(employee_id=emp.id, date=today, check_in=datetime.utcnow())
    db.add(att)
    db.commit()
    return {"message": "Checked in"}

@router.post("/check-out")
def check_out(user=Depends(get_current_user), db=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.user_id == user.id).first()
    today = date.today()
    att = db.query(Attendance).filter_by(employee_id=emp.id, date=today).first()
    if not att:
        raise HTTPException(400, "Not checked in")
    att.check_out = datetime.utcnow()
    db.commit()
    return {"message": "Checked out"}

@router.get("/me")
def my_attendance(user=Depends(get_current_user), db=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.user_id == user.id).first()
    return db.query(Attendance).filter(Attendance.employee_id==emp.id).all()

