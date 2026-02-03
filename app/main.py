from fastapi import FastAPI
from app.routes import auth, departments, employees, attendance, leaves
from app.database import Base, engine
from app.config import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(auth.router)
app.include_router(departments.router)
app.include_router(employees.router)
app.include_router(attendance.router)
app.include_router(leaves.router)
