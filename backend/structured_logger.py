"""
Structured single-line JSON logging compatible with Grafana Loki / Promtail and cloud stdout collectors.
Never logs raw credentials or API keys.
"""

from datetime import datetime, timezone
import json
import os
from queue import Empty, Full, Queue
import sys
from threading import Thread
from time import time_ns
from typing import Any, Dict

import httpx


_loki_host = os.environ.get("NIRMANSETU_LOKI_HOSTPORT", "").strip()
_loki_queue: Queue = Queue(maxsize=1000)


def _ship_to_loki() -> None:
    with httpx.Client(timeout=4.0) as client:
        while True:
            batch = [_loki_queue.get()]
            while len(batch) < 100:
                try:
                    batch.append(_loki_queue.get_nowait())
                except Empty:
                    break
            streams: Dict[tuple, list] = {}
            for labels, timestamp, line in batch:
                streams.setdefault(labels, []).append([timestamp, line])
            try:
                response = client.post(
                    f"http://{_loki_host}/loki/api/v1/push",
                    json={"streams": [
                        {"stream": dict(labels), "values": sorted(values)}
                        for labels, values in streams.items()
                    ]},
                )
                response.raise_for_status()
            except httpx.HTTPError:
                print("Loki delivery failed; this batch remains available in service stdout.", file=sys.stderr, flush=True)


if _loki_host:
    Thread(target=_ship_to_loki, daemon=True, name="loki-log-delivery").start()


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
        line = json.dumps(record, ensure_ascii=False)
        sys.stdout.write(line + "\n")
        sys.stdout.flush()
        if _loki_host:
            labels = (("job", "nirmansetu-stack"), ("service", service), ("level", record["level"]), ("event", event))
            _loki_queue.put_nowait((labels, str(time_ns()), line))
    except (Full, OSError, TypeError, ValueError):
        return
