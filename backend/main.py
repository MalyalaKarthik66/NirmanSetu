import json
from datetime import datetime
from typing import Dict, List, Optional
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel

from .config import DATA_STORE_DIR, GEMINI_API_KEY
from .extractor import extract_documents_hybrid
from .gazette_scraper import (
    connect_and_scrape_gazette,
    disconnect_and_reset_gazette,
    get_matrix_with_live_values,
    load_gazette_state,
    publish_lab_amendments_and_sync,
)
from .pdf_dossier import build_compliance_dossier_pdf
from .gov_news_feed import get_civic_news_feed
from .phase2_presets import PHASE2_TEST_CASES, list_phase2_case_summaries
from .presets import PRESET_DEFINITIONS, list_preset_summaries
from .rag_assistant import RAG_INDEX, answer_regulatory_question, generate_executive_narrative
from .rule_engine import evaluate_application
from .schemas import (
    ChatRequest,
    ChatResponse,
    ComplianceEvaluationRequest,
    ComplianceReport,
    OfficerDecisionRequest,
)

app = FastAPI(
    title="NirmanSetu API — Hyderabad Building Permit & Regulatory Compliance Intelligence",
    version="1.0.0-phase1",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

REPORTS_FILE = DATA_STORE_DIR / "reports.json"
REPORTS_CACHE: Dict[str, ComplianceReport] = {}


def _load_store():
    if REPORTS_FILE.exists():
        try:
            raw = json.loads(REPORTS_FILE.read_text(encoding="utf-8"))
            for k, v in raw.items():
                REPORTS_CACHE[k] = ComplianceReport(**v)
        except Exception:
            pass


def _save_store():
    try:
        serialized = {k: v.model_dump() for k, v in REPORTS_CACHE.items()}
        REPORTS_FILE.write_text(json.dumps(serialized, indent=2), encoding="utf-8")
    except Exception:
        pass


_load_store()


def _seed_initial_officer_case():
    """Seed input_10 and input_04 on first start so Saved Cases & Officer Desk immediately showcase real data."""
    if not REPORTS_CACHE:
        for pid in ("input_03", "input_04", "input_10"):
            req = PRESET_DEFINITIONS[pid]["request"]
            rep = evaluate_application(req, preserve_exact_id=True)
            rep.ai_executive_summary = (
                f"Pre-loaded reference audit for {rep.project_title}. Verdict: {rep.overall_verdict.replace('_', ' ')} "
                f"({rep.readiness_score_pct}% readiness score) under {rep.jurisdiction.sanctioning_authority}."
            )
            REPORTS_CACHE[rep.report_id] = rep
        _save_store()


_seed_initial_officer_case()


@app.get("/api/health")
def health():
    g_st = load_gazette_state()
    return {
        "status": "ok",
        "service": "NirmanSetu Hyderabad Building Compliance Engine",
        "phase": "Phase 1 + Phase 2 Autonomous Gazette Intelligence",
        "gemini_key_configured": bool(GEMINI_API_KEY),
        "rag_chunks_indexed": len(RAG_INDEX.chunks),
        "saved_reports": len(REPORTS_CACHE),
        "gazette_connected": bool(g_st.get("connected")),
        "active_gazette_orders": len(g_st.get("scraped_orders", [])) if g_st.get("connected") else 0,
    }


@app.get("/api/presets")
def get_presets():
    return {"presets": list_preset_summaries()}


@app.get("/api/news")
def get_gov_news(category: str = "ALL"):
    return get_civic_news_feed(category=category)


@app.get("/api/presets/{preset_id}")
def get_preset_detail(preset_id: str):
    if preset_id not in PRESET_DEFINITIONS:
        raise HTTPException(status_code=404, detail=f"Preset '{preset_id}' not found")
    item = PRESET_DEFINITIONS[preset_id]
    return {
        "preset_id": preset_id,
        "folder": item["folder"],
        "short_label": item["short_label"],
        "tagline": item["tagline"],
        "expected_verdict": item["expected_verdict"],
        "request": item["request"].model_dump(),
    }


@app.post("/api/extract")
async def extract_pdfs(files: List[UploadFile] = File(...)):
    if not files:
        raise HTTPException(status_code=400, detail="Please upload at least one PDF document.")
    payload = []
    for f in files:
        content = await f.read()
        if not content:
            continue
        payload.append((f.filename or "document.pdf", content))
    if not payload:
        raise HTTPException(status_code=400, detail="Uploaded files were empty.")
    result = extract_documents_hybrid(payload, use_gemini=True)
    return result


@app.post("/api/evaluate", response_model=ComplianceReport)
def evaluate(req: ComplianceEvaluationRequest):
    report = evaluate_application(req)
    if req.generate_ai_narrative:
        report.ai_executive_summary = generate_executive_narrative(report)
    else:
        report.ai_executive_summary = report.verdict_headline
    REPORTS_CACHE[report.report_id] = report
    _save_store()
    return report


@app.get("/api/reports")
def list_reports():
    items = []
    for r in sorted(REPORTS_CACHE.values(), key=lambda x: x.generated_at, reverse=True):
        items.append({
            "report_id": r.report_id,
            "generated_at": r.generated_at,
            "project_title": r.project_title,
            "applicant_name": r.applicant_name,
            "overall_verdict": r.overall_verdict,
            "readiness_score_pct": r.readiness_score_pct,
            "sanctioning_authority": r.jurisdiction.sanctioning_authority,
            "officer_escalations_count": len(r.officer_escalations),
        })
    return {"reports": items}


@app.get("/api/reports/{report_id}", response_model=ComplianceReport)
def get_report(report_id: str):
    if report_id not in REPORTS_CACHE:
        raise HTTPException(status_code=404, detail="Report not found")
    return REPORTS_CACHE[report_id]


@app.get("/api/report/{report_id}/pdf")
def download_report_pdf(report_id: str):
    if report_id not in REPORTS_CACHE:
        raise HTTPException(status_code=404, detail="Report not found")
    pdf_bytes = build_compliance_dossier_pdf(REPORTS_CACHE[report_id])
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="NirmanSetu_Dossier_{report_id}.pdf"'
        },
    )


@app.post("/api/chat", response_model=ChatResponse)
def chat_rag(req: ChatRequest):
    active_report = REPORTS_CACHE.get(req.report_id) if req.report_id else None
    return answer_regulatory_question(req.question, active_report, req.history)


@app.get("/api/officer/cases")
def list_officer_cases():
    cases = []
    for r in sorted(REPORTS_CACHE.values(), key=lambda x: x.generated_at, reverse=True):
        if r.officer_escalations:
            cases.append({
                "report_id": r.report_id,
                "project_title": r.project_title,
                "applicant_name": r.applicant_name,
                "overall_verdict": r.overall_verdict,
                "sanctioning_authority": r.jurisdiction.sanctioning_authority,
                "generated_at": r.generated_at,
                "escalations": [e.model_dump() for e in r.officer_escalations],
            })
    return {"cases": cases}


@app.post("/api/officer/cases/{report_id}/decision")
def record_officer_decision(report_id: str, body: OfficerDecisionRequest):
    if report_id not in REPORTS_CACHE:
        raise HTTPException(status_code=404, detail="Report not found")
    rep = REPORTS_CACHE[report_id]
    updated = False
    for esc in rep.officer_escalations:
        if esc.escalation_code == body.escalation_code:
            esc.officer_decision = body.decision
            esc.officer_remarks = body.remarks
            esc.decided_by = body.officer_name
            esc.decided_at = datetime.now().strftime("%Y-%m-%d %H:%M IST")
            updated = True
            break
    if not updated:
        raise HTTPException(status_code=404, detail=f"Escalation code {body.escalation_code} not found on report")
    _save_store()
    return {"status": "updated", "report_id": report_id, "escalation_code": body.escalation_code, "decision": body.decision}


# =============================================================================
# PHASE 2 REGULATORY LAB & LIVE GAZETTE SCRAPER ORCHESTRATION ENDPOINTS
# (Used exclusively by the standalone Regulatory Lab site on Port 5174)
# =============================================================================
class LabPublishAmendmentsRequest(BaseModel):
    updates: Dict[str, float]
    custom_go_number: Optional[str] = None


@app.get("/api/lab/state")
def get_lab_state():
    data = get_matrix_with_live_values()
    data["phase2_cases"] = list_phase2_case_summaries()
    return data


@app.post("/api/lab/connect")
def connect_lab_gazette():
    try:
        connect_and_scrape_gazette()
        data = get_matrix_with_live_values()
        data["phase2_cases"] = list_phase2_case_summaries()
        return data
    except Exception as e:
        raise HTTPException(
            status_code=502,
            detail=f"Could not connect to Telangana e-Gazette Portal at http://127.0.0.1:8001: {e}",
        )


@app.post("/api/lab/publish-and-sync")
def publish_and_sync_lab(body: LabPublishAmendmentsRequest):
    try:
        publish_lab_amendments_and_sync(body.updates, custom_go_number=body.custom_go_number)
        data = get_matrix_with_live_values()
        data["phase2_cases"] = list_phase2_case_summaries()
        return data
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gazette publish & scrape failed: {e}")


@app.post("/api/lab/reset")
def reset_lab_gazette():
    disconnect_and_reset_gazette()
    data = get_matrix_with_live_values()
    data["phase2_cases"] = list_phase2_case_summaries()
    return data

