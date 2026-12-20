"""
Standalone Telangana State Government MA&UD e-Gazette & BuildNow Orders Portal (Port 8001).
Simulates an authentic State Government Gazette portal hosting real official G.O. PDFs
so NirmanSetu's Phase-2 Autonomous Web Scraper + 2-Layer Gemini Extractor can scrape HTML & PDFs over HTTP.
"""
import hashlib
import json
from datetime import datetime
from html import escape
from pathlib import Path
import re
from threading import RLock
from typing import Any, Dict, List
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, Response
from pydantic import BaseModel

from .config import DATA_STORE_DIR
from .database import db_load_gazette_orders, db_replace_gazette_orders
from .gov_go_pdf_builder import build_official_telangana_go_pdf
from .metrics import attach_prometheus_observability
from .operator_access import require_gazette_writer
from .structured_logger import log_json_event

GOV_PORTAL_DIR = DATA_STORE_DIR / "gov_gazette_portal"
GOV_PDF_DIR = GOV_PORTAL_DIR / "pdfs"
GOV_REGISTRY_FILE = GOV_PORTAL_DIR / "gazette_registry.json"
GOV_PDF_DIR.mkdir(parents=True, exist_ok=True)
GOV_SERVICE = "telangana-egazette-portal"
_registry_lock = RLock()

gov_app = FastAPI(
    title="Government of Telangana — MA&UD Official e-Gazette & BuildNow Orders Repository",
    version="2026.12",
)

gov_app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
attach_prometheus_observability(gov_app, service_name=GOV_SERVICE)


class GazetteAmendmentRow(BaseModel):
    parameter_key: str
    rule_clause: str
    parameter_label: str
    previous_value: str
    amended_value: str
    unit: str = ""
    supersedes_citation: str = "G.O.Ms.No.168/2012"


class PublishGazetteOrderRequest(BaseModel):
    go_number: str
    issue_date: str = "19-12-2026"
    department_branch: str = "Municipal Administration & Urban Development (Plg.III) Department"
    subject_title: str
    abstract_text: str
    references_read: List[str]
    preamble_paragraphs: List[str]
    amendments: List[GazetteAmendmentRow]


def _write_go_entry(entry_meta: Dict[str, Any], amendments: List[Dict[str, str]]) -> Dict[str, Any]:
    pdf_bytes = build_official_telangana_go_pdf(
        go_number=entry_meta["go_number"],
        issue_date=entry_meta["issue_date"],
        department_branch=entry_meta["department_branch"],
        abstract_text=entry_meta["abstract_text"],
        references_read=entry_meta["references_read"],
        preamble_paragraphs=entry_meta["preamble_paragraphs"],
        amendments=amendments,
    )
    sha = hashlib.sha256(pdf_bytes).hexdigest()[:16].upper()
    slug = re.sub(r"[^A-Za-z0-9_-]", "_", entry_meta["go_number"])[:100]
    filename = f"{slug}_{sha[:6]}.pdf"
    (GOV_PDF_DIR / filename).write_bytes(pdf_bytes)
    entry_meta["pdf_filename"] = filename
    entry_meta["pdf_url"] = f"/gazette/pdfs/{filename}"
    entry_meta["sha256"] = sha
    entry_meta["file_size_kb"] = round(len(pdf_bytes) / 1024.0, 1)
    entry_meta["amendments"] = amendments
    return entry_meta


def seed_baseline_gazette_orders() -> List[Dict[str, Any]]:
    """
    Seeds the Telangana e-Gazette Portal with 3 authentic baseline Government Orders:
      1. G.O.Ms.No. 95, MA&UD (21-03-2026) — Existing High-Rise 21m & Mandatory 3%/5% TDR Baseline
      2. G.O.Ms.No. 101, MA&UD (12-11-2026) — Telangana Net-Zero Rooftop Solar PV Baseline (5.0 kWp / 1000 sq.m BUA on plots >=1500 sq.m)
      3. G.O.Ms.No. 102, MA&UD (28-11-2026) — Telangana EV Mobility Baseline Quota (5.0% EV Charging Bays in Multi-Unit/Commercial Parking)
    All 4 Phase-2 test cases PASS under these baseline Gazette orders!
    """
    for old_pdf in GOV_PDF_DIR.glob("*.pdf"):
        try:
            old_pdf.unlink()
        except Exception:
            pass

    entries: List[Dict[str, Any]] = []

    e1 = _write_go_entry(
        {
            "go_id": "GO-95-2026",
            "go_number": "G.O.Ms.No. 95, MA&UD",
            "issue_date": "21-03-2026",
            "department_branch": "Municipal Administration & Urban Development (Plg.III) Department",
            "subject_title": "Telangana Building Rules — High-Rise Definition (21m) & Mandatory TDR Loading Slabs (3% / 5%)",
            "abstract_text": (
                "Municipal Administration & Urban Development Department — Telangana Building Rules, 2012 — "
                "Amendment to Rule 2(f) High-Rise threshold (21.0m) and Rule 17(f)(xii) Mandatory TDR utilization "
                "slabs for floors above 10th floor — Consolidated Gazette Notification — Orders — Issued."
            ),
            "references_read": [
                "G.O.Ms.No. 168, MA&UD Department, dated 07.04.2012.",
                "G.O.Ms.No. 16, MA&UD Department, dated 16.01.2026.",
                "Lr.No. 1842/Plg/HMDA/2026 from Metropolitan Commissioner, HMDA, dated 10.03.2026.",
            ],
            "preamble_paragraphs": [
                "Government after careful examination of representations received from stakeholders and recommendations of HMDA, hereby confirm the consolidated baseline High-Rise definition at 21.0 meters and tiered mandatory TDR utilization slabs.",
            ],
            "is_baseline": True,
        },
        [
            {
                "parameter_key": "high_rise_min_height_m",
                "rule_clause": "Rule 2(f)",
                "parameter_label": "Minimum Height Defining High-Rise Building",
                "previous_value": "18.0",
                "amended_value": "21.0",
                "unit": "m",
                "supersedes_citation": "G.O.Ms.No.168/2012 Rule 2(f)",
            },
            {
                "parameter_key": "tdr_floors_11_to_20_pct",
                "rule_clause": "Rule 17(f)(xii)(a)",
                "parameter_label": "Mandatory TDR Loading on BUA Above 10th Floor (11-20 Flrs)",
                "previous_value": "10.0",
                "amended_value": "3.0",
                "unit": "%",
                "supersedes_citation": "G.O.Ms.No.16/2026 Clause 17(f)(xii)",
            },
            {
                "parameter_key": "tdr_above_20_floors_pct",
                "rule_clause": "Rule 17(f)(xii)(b)",
                "parameter_label": "Mandatory TDR Loading on BUA Above 20th Floor (>20 Flrs)",
                "previous_value": "10.0",
                "amended_value": "5.0",
                "unit": "%",
                "supersedes_citation": "G.O.Ms.No.16/2026 Clause 17(f)(xii)",
            },
        ],
    )
    entries.append(e1)

    e2 = _write_go_entry(
        {
            "go_id": "GO-101-2026",
            "go_number": "G.O.Ms.No. 101, MA&UD",
            "issue_date": "12-11-2026",
            "department_branch": "Municipal Administration & Urban Development (AMRUT & Climate Cell) Department",
            "subject_title": "Telangana Net-Zero Buildings Mandate — Minimum On-Site Rooftop Solar PV Capacity (5.0 kWp / 1000 sq.m BUA)",
            "abstract_text": (
                "Municipal Administration & Urban Development Department — Telangana Net-Zero & Renewable Energy "
                "Integration in Building Permissions —Insertion of Rule 15(i) prescribing minimum On-Site Rooftop "
                "Solar Photovoltaic (PV) capacity for plots >= 1500 sq.m — Orders — Issued."
            ),
            "references_read": [
                "G.O.Ms.No. 168, MA&UD Department, dated 07.04.2012 (Rule 15).",
                "G.O.Ms.No. 50, MA&UD Department, dated 31.03.2023 (Telangana Cool Roof Policy).",
                "Telangana Clean & Green Energy Policy 2025-2030, Energy Department.",
            ],
            "preamble_paragraphs": [
                "In order to accelerate decentralized rooftop solar power across the Core Urban Region (GHMC, Cyberabad MC, Malkajgiri MC) and HMDA limits, Government hereby insert Rule 15(i) in Telangana Building Rules, 2012.",
                "Every new multi-unit residential, commercial, institutional, or IT/ITES building on a plot measuring 1,500 sq.m and above shall install a minimum on-site Rooftop Solar PV capacity per 1,000 sq.m of habitable built-up area as specified in the Schedule below.",
            ],
            "is_baseline": True,
        },
        [
            {
                "parameter_key": "rooftop_solar_min_kwp_per_1000sqm_bua",
                "rule_clause": "Rule 15(i)",
                "parameter_label": "Minimum On-Site Rooftop Solar PV Capacity per 1000 sq.m BUA (Plots >=1500 sq.m)",
                "previous_value": "0.0",
                "amended_value": "5.0",
                "unit": "kWp",
                "supersedes_citation": "G.O.Ms.No.168/2012 Rule 15(a)(xi)",
            }
        ],
    )
    entries.append(e2)

    e3 = _write_go_entry(
        {
            "go_id": "GO-102-2026",
            "go_number": "G.O.Ms.No. 102, MA&UD",
            "issue_date": "28-11-2026",
            "department_branch": "Municipal Administration & Urban Development (Urban Mobility) Department",
            "subject_title": "Telangana Electric Vehicle (EV) Building Readiness — Minimum 5.0% Dedicated EV Charging Bays",
            "abstract_text": (
                "Municipal Administration & Urban Development Department — Amendment to Rule 15(f) of Telangana "
                "Building Rules, 2012 (G.O.Ms.No. 49/2023) — Quantified minimum percentage of off-street parking bays "
                "equipped with dedicated EV charging points in all multi-unit & non-residential buildings — Orders — Issued."
            ),
            "references_read": [
                "G.O.Ms.No. 62, MA&UD Department, dated 21.03.2020.",
                "G.O.Ms.No. 49, MA&UD Department, dated 31.03.2023 (AMRUT 2.0 EV Charging Mandate).",
                "Ministry of Power Consolidated EV Charging Infrastructure Guidelines, 2024.",
            ],
            "preamble_paragraphs": [
                "Whereas G.O.Ms.No. 49/2023 mandated EV charging infrastructure qualitatively without specifying a minimum percentage quota of parking bays, scrutiny officers observed inconsistent compliance across high-density projects.",
                "Government hereby prescribe a quantified minimum percentage of provided parking area/bays to be equipped with dedicated metered EV charging circuits in all buildings other than individual residential houses.",
            ],
            "is_baseline": True,
        },
        [
            {
                "parameter_key": "ev_fast_charging_bays_min_pct",
                "rule_clause": "Rule 15(f)(ii)",
                "parameter_label": "Minimum Dedicated EV Charging Bays (% of Provided Parking)",
                "previous_value": "Qualitative",
                "amended_value": "5.0",
                "unit": "%",
                "supersedes_citation": "G.O.Ms.No.49/2023 Rule 15(f)",
            }
        ],
    )
    entries.append(e3)

    # Reverse chronological order (newest at top)
    entries_rev = list(reversed(entries))
    db_replace_gazette_orders(entries_rev)
    try:
        GOV_REGISTRY_FILE.write_text(json.dumps(entries_rev, indent=2), encoding="utf-8")
    except Exception:
        pass
    return entries_rev


def load_gazette_registry() -> List[Dict[str, Any]]:
    with _registry_lock:
        return _load_gazette_registry()


def _load_gazette_registry() -> List[Dict[str, Any]]:
    data = db_load_gazette_orders()
    if not data and GOV_REGISTRY_FILE.exists():
        try:
            data = json.loads(GOV_REGISTRY_FILE.read_text(encoding="utf-8"))
            if data:
                db_replace_gazette_orders(data)
        except Exception:
            data = []
    if not data:
        return seed_baseline_gazette_orders()
    for item in data:
        if not (GOV_PDF_DIR / item["pdf_filename"]).exists():
            return seed_baseline_gazette_orders()
    return data


@gov_app.get("/api/health")
def gov_health():
    orders = load_gazette_registry()
    return {"status": "ok", "service": "telangana-egazette-portal", "orders_count": len(orders)}


@gov_app.get("/api/gov/orders")
def api_list_orders():
    orders = load_gazette_registry()
    return {
        "portal": "Telangana State e-Gazette — MA&UD Statutory Repository",
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        "count": len(orders),
        "orders": orders,
    }


@gov_app.post("/api/gov/publish", dependencies=[Depends(require_gazette_writer)])
def api_publish_order(req: PublishGazetteOrderRequest):
    with _registry_lock:
        return _publish_order(req)


def _publish_order(req: PublishGazetteOrderRequest):
    orders = load_gazette_registry()
    entry_meta = {
        "go_id": f"GO-SIM-{len(orders) + 105}",
        "go_number": req.go_number,
        "issue_date": req.issue_date,
        "department_branch": req.department_branch,
        "subject_title": req.subject_title,
        "abstract_text": req.abstract_text,
        "references_read": req.references_read,
        "preamble_paragraphs": req.preamble_paragraphs,
        "is_baseline": False,
        "published_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
    }
    created = _write_go_entry(entry_meta, [a.model_dump() for a in req.amendments])
    orders.insert(0, created)
    db_replace_gazette_orders(orders)
    try:
        GOV_REGISTRY_FILE.write_text(json.dumps(orders, indent=2), encoding="utf-8")
    except Exception:
        pass
    log_json_event(GOV_SERVICE, "gazette_order_published", orders_count=len(orders))
    return {"status": "published", "order": created, "total_orders": len(orders)}


@gov_app.post("/api/gov/reset", dependencies=[Depends(require_gazette_writer)])
def api_reset_portal():
    with _registry_lock:
        orders = seed_baseline_gazette_orders()
    log_json_event(GOV_SERVICE, "gazette_reset", orders_count=len(orders))
    return {"status": "reset_to_baseline", "total_orders": len(orders), "orders": orders}


@gov_app.get("/gazette/pdfs/{filename}")
def serve_gazette_pdf(filename: str):
    safe_name = Path(filename).name
    p = GOV_PDF_DIR / safe_name
    if not p.is_file() or not any(order["pdf_filename"] == safe_name for order in load_gazette_registry()):
        raise HTTPException(status_code=404, detail="Gazette PDF not found")
    return Response(
        content=p.read_bytes(),
        media_type="application/pdf",
        headers={"Content-Disposition": f'inline; filename="{safe_name}"'},
    )


@gov_app.get("/", response_class=HTMLResponse)
@gov_app.get("/gazette", response_class=HTMLResponse)
def render_official_gov_portal():
    """Renders an authentic Government of Telangana MA&UD e-Gazette HTML Portal for both humans & NirmanSetu's web scraper."""
    orders = load_gazette_registry()
    rows_html = []
    for idx, o in enumerate(orders, start=1):
        badge = (
            '<span style="background:#FFF3CD;color:#7A4F01;border:1px solid #E6C770;padding:3px 8px;border-radius:3px;font-size:11px;font-weight:700;white-space:nowrap;display:inline-block;">EXTRAORDINARY AMENDMENT</span>'
            if not o.get("is_baseline")
            else '<span style="background:#E6F2EA;color:#154D26;border:1px solid #B7D8C2;padding:3px 8px;border-radius:3px;font-size:11px;font-weight:700;white-space:nowrap;display:inline-block;">GAZETTED IN FORCE</span>'
        )
        clauses = escape(", ".join(f"{a['rule_clause']} ({a['amended_value']}{a.get('unit','')})" for a in o.get("amendments", [])))
        o = {key: escape(value) if isinstance(value, str) else value for key, value in o.items()}
        rows_html.append(
            f"""
            <tr class="gazette-row" data-go-id="{o['go_id']}" data-go-number="{o['go_number']}" data-issue-date="{o['issue_date']}" data-sha256="{o['sha256']}" data-is-baseline="{str(o.get('is_baseline', True)).lower()}">
              <td style="padding:12px 14px;border-bottom:1px solid #D9DFE7;font-family:monospace;font-size:12px;color:#334155;">{idx:02d}</td>
              <td style="padding:12px 14px;border-bottom:1px solid #D9DFE7;">
                <div style="font-weight:700;color:#0B2E59;font-size:13.5px;">{o['go_number']}</div>
                <div style="font-size:11.5px;color:#526071;margin-top:2px;">Dated: <strong>{o['issue_date']}</strong></div>
              </td>
              <td style="padding:12px 14px;border-bottom:1px solid #D9DFE7;">
                <div style="margin-bottom:4px;">{badge}</div>
                <div style="font-weight:600;color:#1E293B;font-size:13px;line-height:1.4;">{o['subject_title']}</div>
                <div style="font-size:11.5px;color:#475569;margin-top:4px;">{o['department_branch']} • Clauses: <code>{clauses}</code></div>
              </td>
              <td style="padding:12px 14px;border-bottom:1px solid #D9DFE7;font-family:monospace;font-size:11px;color:#475569;">
                SHA256: {o['sha256']}<br/>({o['file_size_kb']} KB PDF)
              </td>
              <td style="padding:12px 14px;border-bottom:1px solid #D9DFE7;text-align:right;white-space:nowrap;">
                <a class="gazette-pdf-link" href="{o['pdf_url']}" target="_blank" style="display:inline-block;background:#0B3B66;color:#FFFFFF;text-decoration:none;padding:7px 13px;border-radius:4px;font-size:12px;font-weight:600;">
                  View Demo PDF &rarr;
                </a>
              </td>
            </tr>
            """
        )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Telangana State e-Gazette | Municipal Administration &amp; Urban Development (MA&amp;UD) G.O. Portal</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; }}
    body {{ margin:0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background:#F2F5F8; color:#1E293B; overflow-x: clip; }}
    .tricolour {{ height:5px; background: linear-gradient(90deg, #FF9933 0%, #FF9933 33%, #FFFFFF 33%, #FFFFFF 66%, #138808 66%, #138808 100%); }}
    .top-strip {{ background:#072340; color:#E2E8F0; font-size:11.5px; padding:6px 28px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px; }}
    .mast {{ background:#FFFFFF; border-bottom:3px solid #0B3B66; padding:18px 28px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px; }}
    .seal {{ width:54px; height:54px; flex-shrink:0; border-radius:50%; border:2px solid #0B3B66; background:#F8FAFC; display:flex; align-items:center; justify-content:center; font-weight:800; color:#0B3B66; font-size:11px; text-align:center; line-height:1.1; }}
    .nav-bar {{ background:#0B3B66; color:#FFFFFF; padding:10px 28px; display:flex; flex-wrap:wrap; gap:10px 24px; font-size:12.5px; font-weight:600; }}
    .container {{ max-width:1220px; margin:24px auto; padding:0 20px; }}
    .notice-box {{ background:#FFFFFF; border:1px solid #CBD5E1; border-left:5px solid #0B3B66; border-radius:5px; padding:14px 18px; margin-bottom:20px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px; }}
    .card {{ background:#FFFFFF; border:1px solid #CBD5E1; border-radius:6px; box-shadow:0 1px 3px rgba(0,0,0,0.05); overflow:hidden; }}
    .card-hdr {{ background:#E9EFF6; padding:13px 18px; border-bottom:1px solid #CBD5E1; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; }}
    .table-wrap {{ width:100%; overflow-x:auto; -webkit-overflow-scrolling:touch; }}
    table {{ width:100%; min-width:720px; border-collapse:collapse; text-align:left; }}
    th {{ background:#F8FAFC; padding:11px 14px; font-size:11.5px; text-transform:uppercase; letter-spacing:0.04em; color:#475569; border-bottom:2px solid #CBD5E1; }}
    tr:hover td {{ background:#F8FAFC; }}
    footer {{ margin-top:42px; background:#072340; color:#CBD5E1; font-size:11.5px; padding:18px 28px; text-align:center; }}
    @media (max-width: 768px) {{
      .top-strip {{ padding:6px 14px; font-size:10.5px; }}
      .mast {{ padding:14px 14px; gap:12px; }}
      .mast h1 {{ font-size:17px !important; }}
      .seal {{ width:44px; height:44px; font-size:9.5px; }}
      .nav-bar {{ padding:8px 14px; font-size:11.5px; gap:8px 14px; }}
      .container {{ margin:14px auto; padding:0 12px; }}
      .notice-box {{ padding:12px 14px; }}
      .card-hdr {{ padding:11px 14px; }}
      footer {{ padding:14px; }}
    }}
  </style>
</head>
<body>
  <div class="tricolour"></div>
  <div class="top-strip">
    <span>NIRMANSETU PROJECT DEMO • SIMULATED TELANGANA e-GAZETTE</span>
    <span>Educational demonstration</span>
  </div>
  <header class="mast">
    <div style="display:flex;align-items:center;gap:15px;">
      <div class="seal">GOVT<br/>OF<br/>TG</div>
      <div>
        <div style="font-size:12px;font-weight:700;color:#0B3B66;letter-spacing:0.06em;text-transform:uppercase;">Municipal Administration &amp; Urban Development Department</div>
        <h1 style="margin:3px 0;font-size:21px;color:#0F172A;font-family:Georgia,serif;">Telangana Building Rules &amp; BuildNow Gazette Notification Portal</h1>
        <div style="font-size:12px;color:#475569;">Statutory Government Orders (G.O.Ms.No.), Circular Memos &amp; Master Plan Amendments</div>
      </div>
    </div>
    <div style="text-align:right;font-size:12px;color:#334155;">
      <div><strong>Portal Status:</strong> <span style="color:#15803D;font-weight:700;">&#9679; LIVE GAZETTE FEED</span></div>
      <div style="margin-top:3px;"><strong>Published Orders:</strong> {len(orders)} Active G.O.s</div>
    </div>
  </header>
  <div class="nav-bar">
    <span>Home / e-Gazette Register</span>
    <span>MA&amp;UD Building Rules (G.O.168 Amendments)</span>
    <span>HYDRAA &amp; FTL Notifications</span>
    <span>TDR &amp; BuildNow Circulars</span>
  </div>

  <main class="container">
    <div class="notice-box">
      <div>
        <strong style="color:#0B2E59;font-size:13.5px;">Machine-readable demonstration orders</strong>
        <div style="font-size:12.5px;color:#475569;margin-top:3px;">
          Sample orders are generated by NirmanSetu to demonstrate how amended planning rules affect case review.
        </div>
      </div>
      <button onclick="window.location.reload()" style="background:#FFFFFF;border:1px solid #94A3B8;padding:7px 14px;border-radius:4px;font-size:12px;font-weight:600;cursor:pointer;color:#0F172A;">
        &#8635; Refresh Gazette Register
      </button>
    </div>

    <div class="card">
      <div class="card-hdr">
        <strong style="font-size:14px;color:#0F172A;">Part-I Extraordinary Gazette Notifications — MA&amp;UD (Plg.III) Department</strong>
        <span style="font-size:12px;color:#475569;">Last Updated: {datetime.now().strftime("%d-%b-%Y %H:%M IST")}</span>
      </div>
      <div class="table-wrap">
        <table id="gazette-register">
          <thead>
            <tr>
              <th style="width:45px;">Sl.</th>
              <th style="width:185px;">G.O. Number &amp; Date</th>
              <th>Subject, Department &amp; Amended Statutory Clauses</th>
              <th style="width:190px;">Digital Digest</th>
              <th style="width:175px;text-align:right;">Demonstration PDF</th>
            </tr>
          </thead>
          <tbody>
            {''.join(rows_html)}
          </tbody>
        </table>
      </div>
    </div>
  </main>

  <footer>
    NirmanSetu • Sreenidhi Institute of Science and Technology project demonstration
  </footer>
</body>
</html>"""
    return HTMLResponse(content=html)
