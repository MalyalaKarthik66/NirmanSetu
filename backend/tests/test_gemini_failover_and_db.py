"""
Automated Verification Suite:
1. Comma-separated multi-key GEMINI_API_KEY parsing & automatic primary->backup failover
2. SQLite WAL shared database CRUD (compliance reports, Gazette orders, AI telemetry)
3. Prometheus OpenMetrics text export (/metrics)
"""

from pathlib import Path
import sys
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from backend.config import parse_comma_separated_keys
from backend.database import db_get_report, db_upsert_report
from backend.gemini_client import call_gemini
from backend.metrics import METRICS


def test_comma_separated_key_parsing():
    raw = "key_primary_111 , key_backup_222,key_tertiary_333, key_primary_111"
    parsed = parse_comma_separated_keys(raw)
    assert parsed == ["key_primary_111", "key_backup_222", "key_tertiary_333"], parsed
    print("[PASS] Comma-separated GEMINI_API_KEY parsing & deduplication")


def test_automatic_primary_to_backup_failover():
    calls = []

    def fake_post(url, params=None, json=None, timeout=25.0):
        k = (params or {}).get("key")
        calls.append(k)
        resp = MagicMock()
        if k == "bad_primary_key":
            resp.status_code = 429  # Quota exhausted on primary key!
            resp.json.return_value = {"error": {"message": "quota exceeded"}}
        else:
            resp.status_code = 200
            resp.json.return_value = {
                "candidates": [
                    {"content": {"parts": [{"text": "Backup key answered successfully."}]}}
                ]
            }
        return resp

    with patch("backend.gemini_client.httpx.post", side_effect=fake_post):
        out = call_gemini(
            prompt="Test failover prompt",
            operation="unit_test_failover",
            override_keys=["bad_primary_key", "good_backup_key"],
        )

    assert out == "Backup key answered successfully."
    assert calls[0] == "bad_primary_key"
    assert calls[1] == "good_backup_key"
    print("[PASS] Automatic primary (429 quota) -> backup Gemini key failover verified")


def test_sqlite_and_prometheus_metrics():
    sample = {
        "report_id": "NS-UNIT-TEST-DB-01",
        "project_title": "SQLite WAL Persistence Test",
        "applicant_name": "Test Applicant",
        "overall_verdict": "READY_FOR_SUBMISSION",
        "readiness_score_pct": 100.0,
        "jurisdiction": {"sanctioning_authority": "GHMC"},
        "generated_at": "2026-12-19 12:00:00 IST",
    }
    db_upsert_report(sample)
    loaded = db_get_report("NS-UNIT-TEST-DB-01")
    assert loaded is not None and loaded["project_title"] == "SQLite WAL Persistence Test"

    # Clean up test row so live API /api/reports stays 100% pure ComplianceReport records
    from backend.database import get_db_connection
    with get_db_connection() as conn:
        conn.execute("DELETE FROM compliance_reports WHERE report_id = ?", ("NS-UNIT-TEST-DB-01",))
        conn.commit()

    METRICS.record_evaluation("READY_FOR_SUBMISSION")
    prom_text = METRICS.render_prometheus_text()
    assert "nirmansetu_gemini_configured_keys_total" in prom_text
    assert "nirmansetu_ai_key_failovers_total" in prom_text
    assert "nirmansetu_compliance_evaluations_total" in prom_text
    print("[PASS] SQLite WAL persistence & Prometheus /metrics OpenMetrics verified")


if __name__ == "__main__":
    test_comma_separated_key_parsing()
    test_automatic_primary_to_backup_failover()
    test_sqlite_and_prometheus_metrics()
    print("\nALL FAILOVER, SQLITE & PROMETHEUS CHECKS PASSED!")
