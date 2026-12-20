import os
import re
from pathlib import Path
from typing import List

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = Path(__file__).resolve().parent
KB_DIR = ROOT_DIR / "hyderabad_rules_kb"
TEST_INPUTS_DIR = ROOT_DIR / "test_inputs"
ON_VERCEL = os.environ.get("VERCEL") == "1" or bool(os.environ.get("VERCEL_ENV"))
ON_RENDER = os.environ.get("RENDER") == "true"
_DEFAULT_DATA_DIR = "/tmp/nirmansetu_data" if ON_VERCEL else str(BACKEND_DIR / "data_store")
DATA_STORE_DIR = Path(os.environ.get("NIRMANSETU_DATA_DIR", _DEFAULT_DATA_DIR))
DATA_STORE_DIR.mkdir(parents=True, exist_ok=True)

GAZETTE_PORTAL_URL = os.environ.get("GAZETTE_PORTAL_URL", "" if ON_VERCEL else "http://127.0.0.1:8001").strip().rstrip("/")
GAZETTE_PUBLIC_URL = os.environ.get("GAZETTE_PUBLIC_URL", GAZETTE_PORTAL_URL).strip().rstrip("/")
OPERATOR_KEY = os.environ.get("NIRMANSETU_OPERATOR_KEY", "")
GAZETTE_WRITE_KEY = os.environ.get("GAZETTE_WRITE_KEY", "")
NIRMANSETU_DB_PATH = Path(
    os.environ.get("NIRMANSETU_DB_PATH", str(DATA_STORE_DIR / "nirmansetu.db"))
)


def parse_comma_separated_keys(raw_value: str) -> List[str]:
    """Splits a single GEMINI_API_KEY env string on commas into ordered [primary, backup_1, backup_2, ...] keys."""
    if not raw_value:
        return []
    cleaned_raw = raw_value.strip().strip('"').strip("'")
    keys: List[str] = []
    for part in cleaned_raw.split(","):
        token = part.strip().strip('"').strip("'")
        if token and token not in keys:
            keys.append(token)
    return keys


def load_gemini_api_keys() -> List[str]:
    """
    Safely loads ordered primary + backup Gemini API keys from GEMINI_API_KEY (comma-separated)
    in OS environment, .env, or .env.txt without ever logging secret values.
    """
    env_val = os.environ.get("GEMINI_API_KEY", "").strip()
    if env_val:
        parsed = parse_comma_separated_keys(env_val)
        if parsed:
            return parsed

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
                        parsed = parse_comma_separated_keys(v)
                        if parsed:
                            return parsed
            found = re.findall(r"AIza[0-9A-Za-z_-]{30,45}", txt)
            if found:
                dedup: List[str] = []
                for fk in found:
                    if fk not in dedup:
                        dedup.append(fk)
                return dedup
    return []


GEMINI_API_KEYS: List[str] = load_gemini_api_keys()
GEMINI_API_KEY: str = GEMINI_API_KEYS[0] if GEMINI_API_KEYS else ""

GEMINI_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-3.1-flash-lite-preview",
    "gemini-3-flash-preview",
    "gemini-flash-lite-latest",
]
