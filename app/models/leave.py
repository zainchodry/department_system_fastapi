from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Leave(Base):
    __tablename__ = "leaves"

    id = Column(Integer, primary_key=True)
    leave_type = Column(String)
    start_date = Column(Date)
    end_date = Column(Date)
    status = Column(String, default="pending")
    employee_id = Column(Integer, ForeignKey("employees.id"))

    employee = relationship("Employee")
