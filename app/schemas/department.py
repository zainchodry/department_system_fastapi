from pydantic import BaseModel
from typing import List, Optional

class DepartmentBase(BaseModel):
    name: str
    description: str | None = None

class DepartmentCreate(DepartmentBase):
    manager_id: int | None = None

class DepartmentOut(DepartmentBase):
    id: int
    status: str
    manager_id: Optional[int]

    class Config:
        orm_mode = True
