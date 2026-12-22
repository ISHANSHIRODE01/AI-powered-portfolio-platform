from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from uuid import uuid4

from routers.auth_router import get_current_user
import models
from sqlalchemy.orm import Session
from database import get_db
import schemas
from services.portfolio_score import calculate_portfolio_score
from services.ai_chat import ask_chatbot
from services.gemini_service import generate_response, AIUnavailable

router = APIRouter(prefix="/ai", tags=["ai"])

class EnhanceRequest(BaseModel):
    text: str
    context: str = "project description"

class EnhanceResponse(BaseModel):
    enhanced_text: str

@router.post("/enhance", response_model=EnhanceResponse)
def enhance_text(request: EnhanceRequest, current_user: models.User = Depends(get_current_user)):
    try:
        prompt = f"Rewrite this description professionally without adding technologies not mentioned:\n{request.text}"
        enhanced_text = generate_response(prompt)
        return EnhanceResponse(enhanced_text=enhanced_text.strip())
    except AIUnavailable:
        raise HTTPException(503, "AI enhancement is temporarily unavailable.")

class AnalyzeRequest(BaseModel):
    pass

@router.post("/analyze", response_model=schemas.PortfolioScoreResponse)
def analyze_portfolio(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return calculate_portfolio_score(current_user, db)

class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=2000)
    user_id: int
    session_id: str = Field(default_factory=lambda: uuid4().hex, min_length=1, max_length=128)

@router.post("/chat")
def recruiter_chat(request: ChatRequest, db: Session = Depends(get_db)):
    user = db.get(models.User, request.user_id)
    if not user or not user.is_active or not user.username:
        raise HTTPException(404, "Profile unavailable")
    answer = ask_chatbot(request.question, request.user_id, request.session_id, db)
    return {"answer": answer}

