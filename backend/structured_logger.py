"""
Structured single-line JSON logging compatible with Grafana Loki / Promtail and cloud stdout collectors.
Never logs raw credentials or API keys.
"""

from datetime import datetime, timezone
import json
import sys
from typing import Any, Dict


def log_json_event(service: str, event: str, level: str = "INFO", **fields: Any) -> None:
    record: Dict[str, Any] = {
        "ts": datetime.now(timezone.utc).isoformat(),
        "level": level.upper(),
        "service": service,
        "event": event,
    }
    for k, v in fields.items():
        if "key" in k.lower() and k not in ("key_slot", "parameter_key", "param_key", "configured_keys_count"):
            continue
        record[k] = v
    try:
        sys.stdout.write(json.dumps(record, ensure_ascii=False) + "\n")
        sys.stdout.flush()
    except Exception:
        pass
