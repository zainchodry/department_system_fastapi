from pydantic import BaseModel
from datetime import date

class EmployeeBase(BaseModel):
    job_title: str
    salary: int
    joining_date: date
    status: str = "active"

class EmployeeCreate(EmployeeBase):
    user_id: int
    department_id: int

class EmployeeOut(EmployeeBase):
    id: int
    user_id: int
    department_id: int

    class Config:
        orm_mode = True
