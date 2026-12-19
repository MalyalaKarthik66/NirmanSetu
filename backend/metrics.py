"""
Thread-safe Prometheus OpenMetrics collector & FastAPI observability middleware for NirmanSetu.
Exposes `/metrics` (text/plain; version=0.0.4) for Prometheus + Grafana dashboards,
with deep emphasis on Gemini AI Primary/Backup Key Usage, Failover Health, Latency, and API Reliability.
"""

from collections import defaultdict
import threading
import time
from typing import Any, Callable, Dict, List, Optional, Tuple
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse

from .config import load_gemini_api_keys
from .structured_logger import log_json_event


class NirmanSetuMetricsRegistry:
    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.started_at = time.time()
        self.http_requests_total: Dict[Tuple[str, str, str, int], int] = defaultdict(int)
        self.http_latency_sum_sec: Dict[Tuple[str, str, str], float] = defaultdict(float)
        self.http_latency_count: Dict[Tuple[str, str, str], int] = defaultdict(int)

        # AI Observability Counters & Latency Series
        self.ai_requests_total: Dict[Tuple[str, str, str, str], int] = defaultdict(int)
        self.ai_key_failovers_total: int = 0
        self.ai_tokens_estimated_total: Dict[str, int] = defaultdict(int)
        self.ai_latencies_ms: List[float] = []

        # Domain Business Metrics
        self.evaluations_total: Dict[str, int] = defaultdict(int)
        self.pdf_extractions_total: int = 0
        self.gazette_scrapes_total: Dict[str, int] = defaultdict(int)
        self.active_gazette_overrides: int = 0

        # Optional SQLite persistence callback
        self._db_ai_writer: Optional[Callable[[Dict[str, Any]], None]] = None

    def set_db_ai_writer(self, writer: Callable[[Dict[str, Any]], None]) -> None:
        self._db_ai_writer = writer

    def record_http(self, service: str, method: str, path: str, status_code: int, duration_sec: float) -> None:
        with self._lock:
            self.http_requests_total[(service, method, path, status_code)] += 1
            self.http_latency_sum_sec[(service, method, path)] += duration_sec
            self.http_latency_count[(service, method, path)] += 1

    def record_ai_event(self, event: Dict[str, Any]) -> None:
        op = str(event.get("operation", "inference"))
        key_slot = str(event.get("key_slot", "key_1"))
        model = str(event.get("model", "gemini"))
        status = str(event.get("status", "unknown"))
        latency_ms = float(event.get("latency_ms", 0.0))
        est_tokens = int(event.get("est_tokens", 0))

        with self._lock:
            self.ai_requests_total[(op, key_slot, model, status)] += 1
            if status in ("key_auth_failover", "quota_failover"):
                self.ai_key_failovers_total += 1
            if est_tokens > 0:
                self.ai_tokens_estimated_total[key_slot] += est_tokens
            if latency_ms > 0:
                self.ai_latencies_ms.append(latency_ms)
                if len(self.ai_latencies_ms) > 1000:
                    self.ai_latencies_ms = self.ai_latencies_ms[-1000:]

        log_json_event(
            "nirmansetu-ai",
            "gemini_api_call",
            level="INFO" if status == "success" else "WARN",
            operation=op,
            key_slot=key_slot,
            model=model,
            status=status,
            http_status=event.get("http_status", 0),
            latency_ms=latency_ms,
            est_tokens=est_tokens,
        )
        if self._db_ai_writer is not None:
            try:
                self._db_ai_writer(event)
            except Exception:
                pass

    def record_evaluation(self, verdict: str) -> None:
        with self._lock:
            self.evaluations_total[verdict] += 1

    def record_pdf_extraction(self) -> None:
        with self._lock:
            self.pdf_extractions_total += 1

    def record_gazette_scrape(self, status: str, active_overrides_count: Optional[int] = None) -> None:
        with self._lock:
            self.gazette_scrapes_total[status] += 1
            if active_overrides_count is not None:
                self.active_gazette_overrides = active_overrides_count
        if status == "error":
            log_json_event("nirmansetu-main-api", "gazette_sync", level="ERROR", status=status)

    def summary_json(self) -> Dict[str, Any]:
        keys_count = len(load_gemini_api_keys())
        with self._lock:
            lats = sorted(self.ai_latencies_ms)
            p50 = lats[len(lats) // 2] if lats else 0.0
            p95 = lats[int(len(lats) * 0.95)] if lats else 0.0
            ai_by_slot: Dict[str, int] = defaultdict(int)
            ai_success = 0
            ai_total = 0
            for (_op, slot, _model, st), cnt in self.ai_requests_total.items():
                ai_by_slot[slot] += cnt
                ai_total += cnt
                if st == "success":
                    ai_success += cnt
            return {
                "uptime_seconds": round(time.time() - self.started_at, 1),
                "configured_gemini_keys_count": keys_count,
                "ai_requests_total": ai_total,
                "ai_requests_success": ai_success,
                "ai_key_failovers_total": self.ai_key_failovers_total,
                "ai_requests_by_key_slot": dict(ai_by_slot),
                "ai_tokens_estimated_by_slot": dict(self.ai_tokens_estimated_total),
                "ai_latency_p50_ms": round(p50, 2),
                "ai_latency_p95_ms": round(p95, 2),
                "pdf_extractions_total": self.pdf_extractions_total,
                "compliance_evaluations_by_verdict": dict(self.evaluations_total),
                "gazette_scrapes_by_status": dict(self.gazette_scrapes_total),
                "active_gazette_overrides": self.active_gazette_overrides,
            }

    def render_prometheus_text(self) -> str:
        keys_count = len(load_gemini_api_keys())
        lines: List[str] = [
            "# HELP nirmansetu_uptime_seconds Process uptime in seconds.",
            "# TYPE nirmansetu_uptime_seconds gauge",
            f"nirmansetu_uptime_seconds {time.time() - self.started_at:.2f}",
            "# HELP nirmansetu_gemini_configured_keys_total Number of comma-separated Gemini API keys configured.",
            "# TYPE nirmansetu_gemini_configured_keys_total gauge",
            f"nirmansetu_gemini_configured_keys_total {keys_count}",
        ]
        with self._lock:
            lines.extend([
                "# HELP nirmansetu_http_requests_total Total HTTP requests handled.",
                "# TYPE nirmansetu_http_requests_total counter",
            ])
            for (svc, method, path, code), cnt in sorted(self.http_requests_total.items()):
                lines.append(
                    f'nirmansetu_http_requests_total{{service="{svc}",method="{method}",path="{path}",status="{code}"}} {cnt}'
                )

            lines.extend([
                "# HELP nirmansetu_http_request_duration_seconds_sum Cumulative HTTP request duration in seconds.",
                "# TYPE nirmansetu_http_request_duration_seconds_sum counter",
                "# HELP nirmansetu_http_request_duration_seconds_count Total timed HTTP requests.",
                "# TYPE nirmansetu_http_request_duration_seconds_count counter",
            ])
            for (svc, method, path), total_s in sorted(self.http_latency_sum_sec.items()):
                c = self.http_latency_count[(svc, method, path)]
                lines.append(
                    f'nirmansetu_http_request_duration_seconds_sum{{service="{svc}",method="{method}",path="{path}"}} {total_s:.6f}'
                )
                lines.append(
                    f'nirmansetu_http_request_duration_seconds_count{{service="{svc}",method="{method}",path="{path}"}} {c}'
                )

            lines.extend([
                "# HELP nirmansetu_ai_requests_total Total Gemini AI invocations by operation, key_slot, model, and status.",
                "# TYPE nirmansetu_ai_requests_total counter",
            ])
            for (op, slot, model, st), cnt in sorted(self.ai_requests_total.items()):
                lines.append(
                    f'nirmansetu_ai_requests_total{{operation="{op}",key_slot="{slot}",model="{model}",status="{st}"}} {cnt}'
                )

            lines.extend([
                "# HELP nirmansetu_ai_key_failovers_total Total automatic failovers from primary to backup Gemini API keys.",
                "# TYPE nirmansetu_ai_key_failovers_total counter",
                f"nirmansetu_ai_key_failovers_total {self.ai_key_failovers_total}",
                "# HELP nirmansetu_ai_tokens_estimated_total Estimated tokens processed per API key slot.",
                "# TYPE nirmansetu_ai_tokens_estimated_total counter",
            ])
            for slot, tok in sorted(self.ai_tokens_estimated_total.items()):
                lines.append(f'nirmansetu_ai_tokens_estimated_total{{key_slot="{slot}"}} {tok}')

            lats = sorted(self.ai_latencies_ms)
            p50 = lats[len(lats) // 2] if lats else 0.0
            p95 = lats[int(len(lats) * 0.95)] if lats else 0.0
            lines.extend([
                "# HELP nirmansetu_ai_latency_ms Gemini AI latency quantiles in milliseconds.",
                "# TYPE nirmansetu_ai_latency_ms gauge",
                f'nirmansetu_ai_latency_ms{{quantile="0.5"}} {p50:.2f}',
                f'nirmansetu_ai_latency_ms{{quantile="0.95"}} {p95:.2f}',
                "# HELP nirmansetu_pdf_extractions_total Total multi-PDF hybrid document extraction runs.",
                "# TYPE nirmansetu_pdf_extractions_total counter",
                f"nirmansetu_pdf_extractions_total {self.pdf_extractions_total}",
                "# HELP nirmansetu_compliance_evaluations_total Total statutory compliance evaluations by verdict.",
                "# TYPE nirmansetu_compliance_evaluations_total counter",
            ])
            for verdict, cnt in sorted(self.evaluations_total.items()):
                lines.append(f'nirmansetu_compliance_evaluations_total{{verdict="{verdict}"}} {cnt}')

            lines.extend([
                "# HELP nirmansetu_gazette_scrapes_total Total autonomous e-Gazette web scrape cycles.",
                "# TYPE nirmansetu_gazette_scrapes_total counter",
            ])
            for st, cnt in sorted(self.gazette_scrapes_total.items()):
                lines.append(f'nirmansetu_gazette_scrapes_total{{status="{st}"}} {cnt}')

            lines.extend([
                "# HELP nirmansetu_active_gazette_overrides Number of active live e-Gazette statutory rule overrides.",
                "# TYPE nirmansetu_active_gazette_overrides gauge",
                f"nirmansetu_active_gazette_overrides {self.active_gazette_overrides}",
            ])

        return "\n".join(lines) + "\n"


METRICS = NirmanSetuMetricsRegistry()


def attach_prometheus_observability(app: FastAPI, service_name: str) -> None:
    """Attaches request timing middleware, `/metrics` Prometheus endpoint, and `/api/metrics/summary` JSON route."""

    @app.middleware("http")
    async def _prom_middleware(request: Request, call_next):
        if request.url.path == "/metrics":
            return await call_next(request)
        t0 = time.perf_counter()
        status = 500
        try:
            response = await call_next(request)
            status = response.status_code
            return response
        finally:
            elapsed = time.perf_counter() - t0
            route = request.scope.get("route")
            path = getattr(route, "path", "/{unmatched}")
            METRICS.record_http(
                service=service_name,
                method=request.method,
                path=path,
                status_code=status,
                duration_sec=elapsed,
            )
            log_json_event(
                service_name,
                "http_request",
                level="ERROR" if status >= 500 else "INFO",
                method=request.method,
                path=path,
                status_code=status,
                duration_ms=round(elapsed * 1000.0, 2),
            )

    @app.get("/metrics", response_class=PlainTextResponse, include_in_schema=False)
    def prometheus_metrics():
        return PlainTextResponse(
            content=METRICS.render_prometheus_text(),
            media_type="text/plain; version=0.0.4; charset=utf-8",
        )

    @app.get("/api/metrics/summary")
    def metrics_summary():
        return METRICS.summary_json()
