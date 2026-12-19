"""
Shared SQLite Database (WAL Mode) for NirmanSetu Main Application, Regulatory Lab, and Telangana e-Gazette Portal.
Ensures ACID persistence and live cross-process / cross-container state synchronization.
"""

from datetime import datetime, timezone
import json
import sqlite3
from typing import Any, Dict, List, Optional

from .config import NIRMANSETU_DB_PATH


def get_db_connection() -> sqlite3.Connection:
    NIRMANSETU_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(NIRMANSETU_DB_PATH), timeout=10.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA busy_timeout=5000;")
    return conn


def init_db() -> None:
    with get_db_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS compliance_reports (
                report_id TEXT PRIMARY KEY,
                project_title TEXT NOT NULL,
                applicant_name TEXT NOT NULL,
                overall_verdict TEXT NOT NULL,
                readiness_score_pct REAL NOT NULL,
                sanctioning_authority TEXT NOT NULL,
                generated_at TEXT NOT NULL,
                payload_json TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS gazette_orders (
                seq_order INTEGER NOT NULL,
                go_id TEXT PRIMARY KEY,
                go_number TEXT NOT NULL,
                issue_date TEXT NOT NULL,
                is_baseline INTEGER NOT NULL DEFAULT 0,
                pdf_filename TEXT NOT NULL,
                payload_json TEXT NOT NULL,
                published_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS gazette_sync_state (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                connected INTEGER NOT NULL DEFAULT 0,
                last_synced_at TEXT,
                payload_json TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS ai_telemetry_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ts TEXT NOT NULL,
                operation TEXT NOT NULL,
                key_slot TEXT NOT NULL,
                model TEXT NOT NULL,
                status TEXT NOT NULL,
                http_status INTEGER NOT NULL DEFAULT 0,
                latency_ms REAL NOT NULL DEFAULT 0.0,
                est_tokens INTEGER NOT NULL DEFAULT 0
            );
            """
        )
        conn.commit()


init_db()


# ---------------------------------------------------------------------------
# Compliance Reports Persistence
# ---------------------------------------------------------------------------
def db_upsert_report(report_dict: Dict[str, Any]) -> None:
    jurisdiction = report_dict.get("jurisdiction") or {}
    with get_db_connection() as conn:
        conn.execute(
            """
            INSERT INTO compliance_reports (
                report_id, project_title, applicant_name, overall_verdict,
                readiness_score_pct, sanctioning_authority, generated_at, payload_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(report_id) DO UPDATE SET
                project_title=excluded.project_title,
                applicant_name=excluded.applicant_name,
                overall_verdict=excluded.overall_verdict,
                readiness_score_pct=excluded.readiness_score_pct,
                sanctioning_authority=excluded.sanctioning_authority,
                generated_at=excluded.generated_at,
                payload_json=excluded.payload_json
            """,
            (
                report_dict["report_id"],
                report_dict.get("project_title", ""),
                report_dict.get("applicant_name", ""),
                report_dict.get("overall_verdict", ""),
                float(report_dict.get("readiness_score_pct", 0.0)),
                jurisdiction.get("sanctioning_authority", ""),
                report_dict.get("generated_at", ""),
                json.dumps(report_dict),
            ),
        )
        conn.commit()


def db_get_report(report_id: str) -> Optional[Dict[str, Any]]:
    with get_db_connection() as conn:
        row = conn.execute(
            "SELECT payload_json FROM compliance_reports WHERE report_id = ?",
            (report_id,),
        ).fetchone()
        if not row:
            return None
        return json.loads(row["payload_json"])


def db_list_all_reports() -> List[Dict[str, Any]]:
    with get_db_connection() as conn:
        rows = conn.execute(
            "SELECT payload_json FROM compliance_reports ORDER BY generated_at DESC"
        ).fetchall()
        return [json.loads(r["payload_json"]) for r in rows]


def db_count_reports() -> int:
    with get_db_connection() as conn:
        row = conn.execute("SELECT COUNT(*) AS cnt FROM compliance_reports").fetchone()
        return int(row["cnt"]) if row else 0


# ---------------------------------------------------------------------------
# Gazette Sync State Persistence
# ---------------------------------------------------------------------------
def db_load_gazette_sync_state() -> Optional[Dict[str, Any]]:
    with get_db_connection() as conn:
        row = conn.execute("SELECT payload_json FROM gazette_sync_state WHERE id = 1").fetchone()
        if not row:
            return None
        return json.loads(row["payload_json"])


def db_save_gazette_sync_state(state: Dict[str, Any]) -> None:
    with get_db_connection() as conn:
        conn.execute(
            """
            INSERT INTO gazette_sync_state (id, connected, last_synced_at, payload_json)
            VALUES (1, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                connected=excluded.connected,
                last_synced_at=excluded.last_synced_at,
                payload_json=excluded.payload_json
            """,
            (
                1 if state.get("connected") else 0,
                state.get("last_synced_at"),
                json.dumps(state),
            ),
        )
        conn.commit()


# ---------------------------------------------------------------------------
# Official Telangana e-Gazette Orders Persistence
# ---------------------------------------------------------------------------
def db_load_gazette_orders() -> List[Dict[str, Any]]:
    with get_db_connection() as conn:
        rows = conn.execute(
            "SELECT payload_json FROM gazette_orders ORDER BY seq_order ASC"
        ).fetchall()
        return [json.loads(r["payload_json"]) for r in rows]


def db_replace_gazette_orders(orders: List[Dict[str, Any]]) -> None:
    with get_db_connection() as conn:
        conn.execute("DELETE FROM gazette_orders")
        for idx, item in enumerate(orders):
            conn.execute(
                """
                INSERT INTO gazette_orders (
                    seq_order, go_id, go_number, issue_date,
                    is_baseline, pdf_filename, payload_json, published_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    idx,
                    item.get("go_id", f"GO-{idx}"),
                    item.get("go_number", ""),
                    item.get("issue_date", ""),
                    1 if item.get("is_baseline") else 0,
                    item.get("pdf_filename", ""),
                    json.dumps(item),
                    item.get("published_at", datetime.now(timezone.utc).isoformat()),
                ),
            )
        conn.commit()


# ---------------------------------------------------------------------------
# AI Telemetry Logs Persistence
# ---------------------------------------------------------------------------
def db_record_ai_event(event: Dict[str, Any]) -> None:
    with get_db_connection() as conn:
        conn.execute(
            """
            INSERT INTO ai_telemetry_logs (
                ts, operation, key_slot, model, status, http_status, latency_ms, est_tokens
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                datetime.now(timezone.utc).isoformat(),
                str(event.get("operation", "inference")),
                str(event.get("key_slot", "key_1")),
                str(event.get("model", "gemini")),
                str(event.get("status", "unknown")),
                int(event.get("http_status", 0)),
                float(event.get("latency_ms", 0.0)),
                int(event.get("est_tokens", 0)),
            ),
        )
        conn.commit()
