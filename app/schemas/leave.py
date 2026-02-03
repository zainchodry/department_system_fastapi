from pydantic import BaseModel
from datetime import date

class LeaveBase(BaseModel):
    leave_type: str
    start_date: date
    end_date: date

class LeaveCreate(LeaveBase):
    employee_id: int

class LeaveOut(LeaveBase):
    id: int
    status: str

    class Config:
        orm_mode = True
