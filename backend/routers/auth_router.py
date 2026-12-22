import re
import secrets
from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from jose import JWTError, jwt

import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/auth", tags=["auth"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, auth.SECRET_KEY, algorithms=[auth.ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(models.User).filter(models.User.email == email).first()
    if user is None or not user.is_active:
        raise credentials_exception
    return user

@router.post("/signup", response_model=schemas.UserResponse)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    reserved = {"demo", "dashboard", "signup", "login", "github", "chat", "ai-enhancer", "_next", "api"}
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", user.username or "") or user.username.lower() in reserved:
        raise HTTPException(400, "Choose a different public username.")
    if not 8 <= len(user.password.encode()) <= 72:
        raise HTTPException(400, "Password must be between 8 and 72 bytes.")
    hashed_password = auth.get_password_hash(user.password)
    new_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password,
        full_name=user.full_name
    )
    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Username or email already registered.")
    db.refresh(new_user)
    return new_user

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not user.is_active or user.username == "demo" or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer", "expires_in": auth.ACCESS_TOKEN_EXPIRE_MINUTES * 60}

@router.get("/me", response_model=schemas.UserResponse)
def read_users_me(current_user: models.User = Depends(get_current_user)):
    return current_user

@router.post("/demo")
def demo_login(db: Session = Depends(get_db)):
    handle = "maya-" + secrets.token_hex(8)
    user = models.User(
        email=f"{handle}@example.com", username=handle, hashed_password="!demo",
        full_name="Maya Rao",
        bio="Backend engineer building reliable data pipelines and tools for ML teams.",
        projects=[
            models.Project(title="Drift Monitor", tech_stack=["Python", "FastAPI", "PostgreSQL"],
                           description="Tracks feature distributions across model releases and flags changes for review."),
            models.Project(title="Queue Inspector", tech_stack=["Redis", "React", "TypeScript"],
                           description="Visualizes job latency and failed retries for a background worker fleet."),
        ],
        skills=[models.Skill(name=name, level=level) for name, level in [
            ("Python", "Advanced"), ("FastAPI", "Advanced"), ("PostgreSQL", "Advanced"),
            ("Redis", "Intermediate"), ("TypeScript", "Intermediate"), ("React", "Intermediate"),
        ]],
    )
    db.add(user)
    db.commit()
    token = auth.create_access_token({"sub": user.email}, timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES))
    return {"access_token": token, "token_type": "bearer", "expires_in": auth.ACCESS_TOKEN_EXPIRE_MINUTES * 60}
