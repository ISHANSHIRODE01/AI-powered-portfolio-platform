from collections import deque
from threading import Lock
from time import monotonic
from fastapi import Request
from fastapi.responses import JSONResponse
from config import ORIGINS
from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base

import models  # to load models before Base.metadata.create_all

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Powered Personal Portfolio Platform API")

# Shared per-process budgets cap provider calls even behind a reverse proxy.
request_budgets = {
    "/auth/demo": 12,
    "/ai/chat": 20,
    "/ai/enhance": 12,
    "/analyze-github": 12,
    "/repos/analyze": 12,
}
request_windows = {path: deque() for path in request_budgets}
request_lock = Lock()


@app.middleware("http")
async def cap_expensive_requests(request: Request, call_next):
    path = request.url.path
    if request.method == "POST" and path in request_budgets:
        with request_lock:
            now = monotonic()
            window = request_windows[path]
            while window and now - window[0] >= 60:
                window.popleft()
            if len(window) >= request_budgets[path]:
                wait = max(1, int(60 - (now - window[0])) + 1)
                return JSONResponse(
                    {"detail": "Too many requests. Try again shortly."},
                    status_code=429,
                    headers={"Retry-After": str(wait)},
                )
            window.append(now)
    return await call_next(request)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Portfolio Platform API"}

@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok"}


from routers import auth_router, projects_router, skills_router, ai_router, portfolio_router, repositories_router, github_router

app.include_router(auth_router.router)
app.include_router(projects_router.router)
app.include_router(skills_router.router)
app.include_router(ai_router.router)
app.include_router(portfolio_router.router)
app.include_router(repositories_router.router)
app.include_router(github_router.router)
