from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from services.github_service import analyze_github_repository

import models, schemas
from database import get_db
from routers.auth_router import get_current_user

router = APIRouter(prefix="/repos", tags=["repositories"])

@router.post("/", response_model=schemas.RepositoryResponse)
def create_repository(repo: schemas.RepositoryCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_repo = models.Repository(**repo.model_dump(), user_id=current_user.id)
    db.add(db_repo)
    db.commit()
    db.refresh(db_repo)
    return db_repo

@router.get("/", response_model=List[schemas.RepositoryResponse])
def get_user_repositories(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Repository).filter(models.Repository.user_id == current_user.id).all()

@router.post("/analyze")
def analyze_repository(url: str, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    result = analyze_github_repository(url)
    repo = result["repository"]
    return {
        "name": repo["name"], "description": repo["description"], "url": url,
        "stars": repo["stargazers_count"], "forks": repo["forks_count"],
        "language": repo["language"], "insights": result["analysis"],
    }
