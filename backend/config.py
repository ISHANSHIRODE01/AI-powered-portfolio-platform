import os
import secrets
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))


def setting(name, default=""):
    value = os.getenv(name, "").strip()
    return default if not value or value.startswith("your_") else value


DATABASE_URL = setting("DATABASE_URL", "sqlite:///./portfolio.db")
JWT_SECRET = setting("JWT_SECRET") or setting("SECRET_KEY") or secrets.token_urlsafe(48)
TOKEN_MINUTES = int(setting("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
ORIGINS = [origin.strip().rstrip("/") for origin in setting(
    "CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000"
).split(",") if origin.strip()]
GEMINI_API_KEY = setting("GEMINI_API_KEY")
GEMINI_MODEL = setting("GEMINI_MODEL", "gemini-2.5-flash")
GITHUB_API_KEY = setting("GITHUB_API_KEY")
REDIS_URL = setting("REDIS_URL")
