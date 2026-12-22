import logging
from sqlalchemy.orm import Session
from config import GEMINI_API_KEY
from services.gemini_service import generate_response, AIUnavailable
from services.redis_service import get_session_history, save_session_history
import models


def ask_chatbot(question: str, user_id: int, session_id: str, db: Session) -> str:
    user = db.get(models.User, user_id)
    facts = [user.full_name or user.username, user.bio or ""]
    facts.extend(f"{s.name} ({s.level})" for s in user.skills)
    facts.extend(f"{p.title}: {p.description} ({', '.join(p.tech_stack or [])})" for p in user.projects)
    summary = "\n".join(filter(None, facts))
    fallback = "AI is unavailable. Here is the public profile summary:\n" + summary
    if not GEMINI_API_KEY:
        return fallback

    user_context = summary
    try:
        from services.vector_service import build_user_vector_store
        docs = build_user_vector_store(user_id, db).similarity_search(question)
        if docs:
            user_context = "\n".join(docs)
    except Exception:
        logging.warning("Vector retrieval unavailable, using profile data")

    session_id = f"{user_id}:{session_id}"
    history = get_session_history(session_id)

    # Step 4: Build prompt
    prompt = (
        "You are an AI assistant representing a professional candidate.\n"
        "Answer the recruiter's questions based on the candidate's profile information below.\n"
        "Be direct, professional, and concise.\n\n"
        f"=== Candidate Profile ===\n{user_context}\n"
    )

    if history:
        prompt += "\n=== Conversation History ===\n"
        for p in history[-4:]:
            prompt += f"Recruiter: {p['user']}\nAssistant: {p['ai']}\n"

    prompt += f"\n=== Recruiter's Question ===\n{question}\n\nAssistant:"

    try:
        answer = generate_response(prompt)
    except AIUnavailable:
        return fallback
    history.append({"user": question, "ai": answer})
    save_session_history(session_id, history[-4:])
    return answer
