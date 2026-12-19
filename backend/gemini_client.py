import json
import time
from typing import Any, Callable, Dict, List, Optional
import httpx

from .config import GEMINI_MODELS, load_gemini_api_keys

# Optional telemetry callback registered by backend.metrics / backend.database
_TELEMETRY_HOOK: Optional[Callable[[Dict[str, Any]], None]] = None


def register_ai_telemetry_hook(hook: Callable[[Dict[str, Any]], None]) -> None:
    global _TELEMETRY_HOOK
    _TELEMETRY_HOOK = hook


def _emit_telemetry(event: Dict[str, Any]) -> None:
    if _TELEMETRY_HOOK is not None:
        try:
            _TELEMETRY_HOOK(event)
        except Exception:
            pass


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
    operation: str = "regulatory_inference",
    override_keys: Optional[List[str]] = None,
) -> Optional[str]:
    """
    Calls Gemini Flash REST API with automatic multi-key comma-separated failover
    (key_1 -> key_2 -> key_3...) AND graceful model fallback. Never logs raw API keys.
    """
    keys = override_keys if override_keys is not None else load_gemini_api_keys()
    if not keys:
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

    for key_idx, api_key in enumerate(keys):
        key_slot = f"key_{key_idx + 1}"
        key_failed_auth_or_quota = False

        for model in GEMINI_MODELS:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            t0 = time.perf_counter()
            try:
                r = httpx.post(
                    url,
                    params={"key": api_key},
                    json=payload,
                    timeout=timeout,
                )
                latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
                if r.status_code == 200:
                    text = _extract_text_from_response(r.json())
                    if text:
                        _emit_telemetry({
                            "operation": operation,
                            "key_slot": key_slot,
                            "model": model,
                            "status": "success",
                            "http_status": 200,
                            "latency_ms": latency_ms,
                            "failover_used": key_idx > 0,
                            "est_tokens": max(1, (len(prompt) + len(text)) // 4),
                        })
                        return text
                elif r.status_code in (400, 401, 403):
                    # Invalid, expired, or restricted key -> immediately failover to next backup key!
                    _emit_telemetry({
                        "operation": operation,
                        "key_slot": key_slot,
                        "model": model,
                        "status": "key_auth_failover",
                        "http_status": r.status_code,
                        "latency_ms": latency_ms,
                        "failover_used": True,
                        "est_tokens": 0,
                    })
                    key_failed_auth_or_quota = True
                    break
                elif r.status_code == 429:
                    # Quota / rate limit on this key -> try next model once or failover to backup key
                    _emit_telemetry({
                        "operation": operation,
                        "key_slot": key_slot,
                        "model": model,
                        "status": "quota_failover",
                        "http_status": 429,
                        "latency_ms": latency_ms,
                        "failover_used": True,
                        "est_tokens": 0,
                    })
                    key_failed_auth_or_quota = True
                    break
                _emit_telemetry({
                    "operation": operation,
                    "key_slot": key_slot,
                    "model": model,
                    "status": "empty_response" if r.status_code == 200 else "provider_error",
                    "http_status": r.status_code,
                    "latency_ms": latency_ms,
                    "est_tokens": 0,
                })
            except Exception:
                latency_ms = round((time.perf_counter() - t0) * 1000.0, 2)
                _emit_telemetry({
                    "operation": operation,
                    "key_slot": key_slot,
                    "model": model,
                    "status": "network_error",
                    "http_status": 0,
                    "latency_ms": latency_ms,
                    "failover_used": key_idx > 0,
                    "est_tokens": 0,
                })
                continue

        if key_failed_auth_or_quota and key_idx + 1 < len(keys):
            continue

    return None


def call_gemini_json(
    prompt: str,
    system_instruction: Optional[str] = None,
    inline_images: Optional[List[Dict[str, str]]] = None,
    timeout: float = 30.0,
    operation: str = "structured_json_extraction",
) -> Optional[dict]:
    raw = call_gemini(
        prompt=prompt,
        system_instruction=system_instruction,
        inline_images=inline_images,
        response_json=True,
        temperature=0.05,
        timeout=timeout,
        operation=operation,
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
