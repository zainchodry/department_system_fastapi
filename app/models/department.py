from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from app.database import Base

department_staff = Table(
    "department_staff",
    Base.metadata,
    Column("department_id", ForeignKey("departments.id")),
    Column("user_id", ForeignKey("users.id"))
)

class Department(Base):
    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)
    description = Column(String)
    status = Column(String, default="pending")
    manager_id = Column(Integer, ForeignKey("users.id"))

    manager = relationship("User", foreign_keys=[manager_id])
    staff = relationship("User", secondary=department_staff)
