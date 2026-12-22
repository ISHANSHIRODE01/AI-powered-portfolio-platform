from config import GEMINI_API_KEY, GEMINI_MODEL


class AIUnavailable(Exception):
    pass


def generate_response(prompt: str) -> str:
    if not GEMINI_API_KEY:
        raise AIUnavailable
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        response = genai.GenerativeModel(GEMINI_MODEL).generate_content(
            prompt, request_options={"timeout": 25, "retry": None}
        )
        answer = response.text.strip()
    except Exception as exc:
        raise AIUnavailable from exc
    if not answer:
        raise AIUnavailable
    return answer
