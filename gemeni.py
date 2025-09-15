# Gemini helper module
# Provides a thin wrapper around the official Google Generative AI Python SDK.
# Set your API key as an environment variable GEMINI_API_KEY, or edit the
# placeholder string below with your key.
#
# NOTE: For security, do NOT commit your real key. Keep it in env vars or a .env file.
import os
from typing import Optional

try:
    import google.generativeai as genai
except Exception as e:
    genai = None  # handled below

# Read API key from environment. Default to placeholder text.
API_KEY = os.environ.get("GEMINI_API_KEY", "(add your api key xxxxxxxxxxxxxxxxxxx)")
MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")

def _get_model():
    if genai is None:
        raise RuntimeError("google-generativeai package is not installed. Run: pip install google-generativeai")
    if API_KEY.strip() in ("", "(add your api key xxxxxxxxxxxxxxxxxxx)"):
        raise RuntimeError("Missing GEMINI_API_KEY. Set the env var or update gemeni.py placeholder.")
    genai.configure(api_key=API_KEY)
    return genai.GenerativeModel(MODEL_NAME)

def ask_gemini(prompt: str, *, timeout: Optional[int] = 60) -> str:
    """Send a prompt to Gemini and return the response text.
    Returns a readable error if configuration is incomplete.
    """
    try:
        model = _get_model()
        resp = model.generate_content(prompt, timeout=timeout)
        # Most SDK responses expose a 'text' convenience property
        if hasattr(resp, "text") and resp.text:
            return resp.text.strip()
        # Fallbacks for variant response structures
        cand = getattr(resp, "candidates", None)
        if cand:
            c0 = cand[0]
            if getattr(c0, "content", None):
                parts = getattr(c0.content, "parts", []) or c0.content
                for part in parts:
                    t = getattr(part, "text", None)
                    if t:
                        return t.strip()
        return str(resp)[:2000]
    except Exception as e:
        return f"[Gemini error] {e}"

if __name__ == "__main__":
    print(ask_gemini("Reply with one witty line about coffee."))
