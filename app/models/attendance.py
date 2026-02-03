from sqlalchemy import Column, Integer, Date, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True)
    date = Column(Date)
    check_in = Column(DateTime)
    check_out = Column(DateTime)
    hours = Column(Float)
    employee_id = Column(Integer, ForeignKey("employees.id"))

    employee = relationship("Employee")
