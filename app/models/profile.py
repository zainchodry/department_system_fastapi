from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    bio = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))

    user = relationship("User", backref="profile")
