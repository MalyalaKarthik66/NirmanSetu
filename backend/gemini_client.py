import json
from typing import Any, Dict, List, Optional
import httpx

from .config import GEMINI_API_KEY, GEMINI_MODELS


def _extract_text_from_response(data: dict) -> str:
    candidates = data.get("candidates") or []
    if not candidates:
        return ""
    parts = (candidates[0].get("content") or {}).get("parts") or []
    texts = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text")]
    return "\n".join(texts).strip()


def call_gemini(
    prompt: str,
    system_instruction: Optional[str] = None,
    inline_images: Optional[List[Dict[str, str]]] = None,
    response_json: bool = False,
    temperature: float = 0.15,
    timeout: float = 25.0,
) -> Optional[str]:
    """Calls Gemini Flash REST API with graceful model fallback. Returns None on failure."""
    if not GEMINI_API_KEY:
        return None

    parts: List[Dict[str, Any]] = [{"text": prompt}]
    if inline_images:
        for img in inline_images:
            parts.append({
                "inline_data": {
                    "mime_type": img.get("mime_type", "image/png"),
                    "data": img["data"],
                }
            })

    payload: Dict[str, Any] = {
        "contents": [{"role": "user", "parts": parts}],
        "generationConfig": {
            "temperature": temperature,
            "maxOutputTokens": 2048,
        },
    }
    if system_instruction:
        payload["system_instruction"] = {"parts": [{"text": system_instruction}]}
    if response_json:
        payload["generationConfig"]["responseMimeType"] = "application/json"

    for model in GEMINI_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        try:
            r = httpx.post(
                url,
                params={"key": GEMINI_API_KEY},
                json=payload,
                timeout=timeout,
            )
            if r.status_code == 200:
                text = _extract_text_from_response(r.json())
                if text:
                    return text
            elif r.status_code in (404, 429, 503):
                continue
        except Exception:
            continue
    return None


def call_gemini_json(
    prompt: str,
    system_instruction: Optional[str] = None,
    inline_images: Optional[List[Dict[str, str]]] = None,
    timeout: float = 30.0,
) -> Optional[dict]:
    raw = call_gemini(
        prompt=prompt,
        system_instruction=system_instruction,
        inline_images=inline_images,
        response_json=True,
        temperature=0.05,
        timeout=timeout,
    )
    if not raw:
        return None
    raw_clean = raw.strip()
    if raw_clean.startswith("```"):
        raw_clean = raw_clean.strip("`")
        if raw_clean.startswith("json"):
            raw_clean = raw_clean[4:]
        raw_clean = raw_clean.strip()
    try:
        return json.loads(raw_clean)
    except Exception:
        start = raw_clean.find("{")
        end = raw_clean.rfind("}")
        if start != -1 and end > start:
            try:
                return json.loads(raw_clean[start : end + 1])
            except Exception:
                return None
    return None
