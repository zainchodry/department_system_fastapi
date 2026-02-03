from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.utils.jwt_handler import *
from app.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, Token, LoginCreate


router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(data: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == data.email).first():
        raise HTTPException(400, "Email already exists")

    user = User(
        username=data.username,
        email=data.email,
        role=data.role,
        password=hash_password(data.password)
    )
    db.add(user)
    db.commit()
    return {"message": "Account created successfully"}

@router.post("/login", response_model=Token)
def login(data: LoginCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid credentials")

    token = access_token({"id": user.id, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}

@router.get("/me")
def my_account(user=Depends(get_current_user)):
    return user
