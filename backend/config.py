import os
import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = Path(__file__).resolve().parent
KB_DIR = ROOT_DIR / "hyderabad_rules_kb"
TEST_INPUTS_DIR = ROOT_DIR / "test_inputs"
DATA_STORE_DIR = BACKEND_DIR / "data_store"
DATA_STORE_DIR.mkdir(parents=True, exist_ok=True)


def load_gemini_api_key() -> str:
    """Safely loads GEMINI_API_KEY from environment, .env, or .env.txt without logging secrets."""
    env_val = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_val:
        return env_val.strip('"').strip("'")

    for candidate in [ROOT_DIR / ".env", ROOT_DIR / ".env.txt", BACKEND_DIR / ".env"]:
        if candidate.exists():
            txt = candidate.read_text(encoding="utf-8", errors="ignore")
            for line in txt.splitlines():
                line_s = line.strip()
                if not line_s or line_s.startswith("#"):
                    continue
                if "=" in line_s:
                    k, v = line_s.split("=", 1)
                    if k.strip() in ("GEMINI_API_KEY", "GOOGLE_API_KEY", "VITE_GEMINI_API_KEY"):
                        cleaned = v.strip().strip('"').strip("'")
                        if cleaned:
                            return cleaned
            m = re.search(r"AIza[0-9A-Za-z_-]{30,45}", txt)
            if m:
                return m.group(0)
    return ""


GEMINI_API_KEY = load_gemini_api_key()
GEMINI_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.1-flash-lite-preview",
    "gemini-3-flash-preview",
    "gemini-flash-lite-latest",
]
