from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from app.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    department_id = Column(Integer, ForeignKey("departments.id"))
    job_title = Column(String)
    salary = Column(Integer)
    joining_date = Column(Date)
    status = Column(String, default="active")

    user = relationship("User")
    department = relationship("Department")
