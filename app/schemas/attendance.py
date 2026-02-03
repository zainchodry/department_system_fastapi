from pydantic import BaseModel
from datetime import date, datetime

class AttendanceBase(BaseModel):
    date: date
    check_in: datetime
    check_out: datetime | None = None
    hours: float | None = None

class AttendanceCreate(AttendanceBase):
    employee_id: int

class AttendanceOut(AttendanceBase):
    id: int

    class Config:
        orm_mode = True
