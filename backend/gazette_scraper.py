"""
Phase 2 Autonomous Gazette Web Scraper & 2-Layer (PyMuPDF + Gemini) JSON Rule-Card Compiler.
Scrapes the Telangana MA&UD e-Gazette Portal (http://127.0.0.1:8001), downloads official G.O. PDFs,
extracts statutory rule mutations via Layer-1 PyMuPDF + Layer-2 Gemini JSON schema,
and updates NirmanSetu's live JSON Rule-Card Overlays & RAG Knowledge Base.
"""
import base64
from datetime import datetime
from html import unescape
import json
import math
import re
from typing import Any, Dict, List, Optional
import fitz  # PyMuPDF
import httpx

from .config import DATA_STORE_DIR, GAZETTE_PORTAL_URL, GAZETTE_PUBLIC_URL, GAZETTE_WRITE_KEY
from .database import db_load_gazette_sync_state, db_save_gazette_sync_state
from .gemini_client import call_gemini_json
from .metrics import METRICS
from .rag_assistant import RAG_INDEX
from .structured_logger import log_json_event

GOV_PORTAL_BASE_URL = GAZETTE_PORTAL_URL
GAZETTE_STATE_FILE = DATA_STORE_DIR / "gazette_sync_state.json"

# 18 Guardrailed Statutory Matrix Parameters across 6 G.O. Domains for the Regulatory Lab
REGULATORY_MATRIX_CATALOG: List[Dict[str, Any]] = [
    # Domain 1: Fire & Life Safety
    {
        "parameter_key": "res_fire_noc_min_height_m",
        "domain": "01 • Fire & Life Safety Thresholds",
        "parameter_label": "Residential Apartment Provisional Fire NOC Threshold",
        "rule_clause": "Rule 5(f)(xv) / TGFD Rc.3455",
        "governing_go": "TGFD Circular Memo Rc.No. 3455/MSB/2026 (07-10-2026)",
        "baseline_value": 24.0,
        "min_realistic": 18.0,
        "max_realistic": 27.0,
        "recommended_sim_value": 21.0,
        "step": 0.5,
        "unit": "m",
        "impacted_case": "p2_case_01 (Madhapur 22.5m Residential Apartment)",
        "hint": "Lowering from 24.0m to 21.0m triggers mandatory Provisional Fire NOC on 21m–23.9m apartments.",
    },
    {
        "parameter_key": "comm_fire_noc_min_height_m",
        "domain": "01 • Fire & Life Safety Thresholds",
        "parameter_label": "Commercial / Office / Hotel Fire NOC Height Threshold",
        "rule_clause": "Rule 5(f)(xv) & Sec 13 Fire Act",
        "governing_go": "G.O.Ms.No. 168/2012 Rule 5(f)(xv)",
        "baseline_value": 15.0,
        "min_realistic": 12.0,
        "max_realistic": 18.0,
        "recommended_sim_value": 12.0,
        "step": 0.5,
        "unit": "m",
        "impacted_case": "p2_case_03 (Kukatpally 14.5m Commercial Complex)",
        "hint": "Lowering from 15.0m to 12.0m requires Fire NOC on Stilt+4 (14.5m) commercial buildings.",
    },
    {
        "parameter_key": "fcc_and_refuge_min_height_m",
        "domain": "01 • Fire & Life Safety Thresholds",
        "parameter_label": "Fire Command Centre (FCC) & Refuge Bay Trigger Height",
        "rule_clause": "NBC Part-4 & Rc.3455/2026",
        "governing_go": "TGFD Rc.No. 3455/MSB/2026",
        "baseline_value": 24.0,
        "min_realistic": 18.0,
        "max_realistic": 30.0,
        "recommended_sim_value": 21.0,
        "step": 1.0,
        "unit": "m",
        "impacted_case": "p2_case_01 (Madhapur 22.5m Apartment)",
        "hint": "Lowering from 24.0m to 21.0m requires ground-floor FCC & refuge bays on 22.5m towers.",
    },
    # Domain 2: High-Rise & Mandatory TDR (G.O.95/2026)
    {
        "parameter_key": "high_rise_min_height_m",
        "domain": "02 • High-Rise Definition & Mandatory TDR (G.O.95/2026)",
        "parameter_label": "Minimum Height Defining High-Rise Building",
        "rule_clause": "Rule 2(f)",
        "governing_go": "G.O.Ms.No. 95, MA&UD (21-03-2026)",
        "baseline_value": 21.0,
        "min_realistic": 18.0,
        "max_realistic": 24.0,
        "recommended_sim_value": 18.0,
        "step": 0.5,
        "unit": "m",
        "impacted_case": "General 18m–21m mid-rise buildings",
        "hint": "Reverting from 21.0m to 18.0m reclassifies 18–21m buildings as High-Rise requiring >=2000 sq.m plots.",
    },
    {
        "parameter_key": "tdr_floors_11_to_20_pct",
        "domain": "02 • High-Rise Definition & Mandatory TDR (G.O.95/2026)",
        "parameter_label": "Mandatory TDR Loading on BUA Above 10th Floor (11–20 Floors)",
        "rule_clause": "Rule 17(f)(xii)(a)",
        "governing_go": "G.O.Ms.No. 95, MA&UD Clause 5(vi)(a)",
        "baseline_value": 3.0,
        "min_realistic": 3.0,
        "max_realistic": 10.0,
        "recommended_sim_value": 6.0,
        "step": 0.5,
        "unit": "%",
        "impacted_case": "p2_case_02 (Financial District 16-Floor Office Tower)",
        "hint": "Raising from 3.0% to 6.0% doubles mandatory upfront permit TDR from 118.1 sq.m to 236.25 sq.m.",
    },
    {
        "parameter_key": "tdr_above_20_floors_pct",
        "domain": "02 • High-Rise Definition & Mandatory TDR (G.O.95/2026)",
        "parameter_label": "Mandatory TDR Loading on BUA Above 20th Floor (>20 Floors)",
        "rule_clause": "Rule 17(f)(xii)(b)",
        "governing_go": "G.O.Ms.No. 95, MA&UD Clause 5(vi)(b)",
        "baseline_value": 5.0,
        "min_realistic": 5.0,
        "max_realistic": 12.0,
        "recommended_sim_value": 8.0,
        "step": 0.5,
        "unit": "%",
        "impacted_case": "Skyscrapers above 20 floors (e.g. Raidurg 28-Floor Tower)",
        "hint": "Raising from 5.0% to 8.0% increases upfront TDR quota on 20+ floor towers.",
    },
    {
        "parameter_key": "high_rise_min_plot_sqm",
        "domain": "02 • High-Rise Definition & Mandatory TDR (G.O.95/2026)",
        "parameter_label": "Minimum Net Plot Size for High-Rise Buildings",
        "rule_clause": "Rule 7(a)(ii)",
        "governing_go": "G.O.Ms.No. 168/2012 & G.O.95/2026",
        "baseline_value": 2000.0,
        "min_realistic": 1800.0,
        "max_realistic": 3000.0,
        "recommended_sim_value": 2600.0,
        "step": 100.0,
        "unit": "sq.m",
        "impacted_case": "p2_case_01 (2,500 sq.m plot at 22.5m height)",
        "hint": "Raising minimum High-Rise plot from 2000 to 2600 sq.m blocks High-Rises on 2000–2550 sq.m plots.",
    },
    # Domain 3: Setbacks & Podium Step-Backs
    {
        "parameter_key": "comm_side_setback_500_to_1000_sqm_m",
        "domain": "03 • Commercial Setbacks & Podium Matrix (G.O.145/2024 & Memo 15579)",
        "parameter_label": "Commercial Table-III(C) Side/Rear Setback (500–1000 sq.m Plot)",
        "rule_clause": "Rule 5 Table-III(C) Rows 4–5",
        "governing_go": "G.O.Ms.No. 145, MA&UD (24-09-2024)",
        "baseline_value": 2.0,
        "min_realistic": 2.0,
        "max_realistic": 3.5,
        "recommended_sim_value": 3.0,
        "step": 0.25,
        "unit": "m",
        "impacted_case": "p2_case_03 (Kukatpally 650 sq.m Commercial — 2.2m sides)",
        "hint": "Tightening side/rear setback from 2.0m to 3.0m invalidates 2.2m side setbacks on 500–1000 sq.m commercial plots.",
    },
    {
        "parameter_key": "comm_front_setback_up_to_12m_road_m",
        "domain": "03 • Commercial Setbacks & Podium Matrix (G.O.145/2024 & Memo 15579)",
        "parameter_label": "Commercial Table-III(C) Front Setback on <=12m Road (<=1000 sq.m)",
        "rule_clause": "Rule 5 Table-III(C) Col. 5",
        "governing_go": "G.O.Ms.No. 145, MA&UD (24-09-2024)",
        "baseline_value": 2.0,
        "min_realistic": 2.0,
        "max_realistic": 4.0,
        "recommended_sim_value": 3.5,
        "step": 0.25,
        "unit": "m",
        "impacted_case": "p2_case_03 (Kukatpally Commercial — 3.0m front)",
        "hint": "Increasing front building line on 12m roads from 2.0m to 3.5m catches 3.0m front setbacks.",
    },
    {
        "parameter_key": "podium_tower_stepback_min_m",
        "domain": "03 • Commercial Setbacks & Podium Matrix (G.O.145/2024 & Memo 15579)",
        "parameter_label": "Minimum Tower Step-Back from Podium Edge",
        "rule_clause": "Rule 7(b)(vi)",
        "governing_go": "Memo No. 15579/Plg.III/2022 (22-12-2022)",
        "baseline_value": 3.0,
        "min_realistic": 3.0,
        "max_realistic": 7.0,
        "recommended_sim_value": 5.0,
        "step": 0.5,
        "unit": "m",
        "impacted_case": "Podium Skyscrapers (e.g. 3.5m tower step-back)",
        "hint": "Raising tower step-back from 3.0m to 5.0m overrides Memo 15579 relaxation.",
    },
    # Domain 4: Off-Street Parking (Table-V)
    {
        "parameter_key": "cure_commercial_office_hotel_parking_pct",
        "domain": "04 • Off-Street Parking Percentages (Table-V G.O.143/2024)",
        "parameter_label": "CURE Commercial Office / Hotel / Retail Off-Street Parking (%)",
        "rule_clause": "Rule 13 Table-V Sl.No.3",
        "governing_go": "G.O.Ms.No. 168/2012 & G.O.143/2024",
        "baseline_value": 40.0,
        "min_realistic": 35.0,
        "max_realistic": 50.0,
        "recommended_sim_value": 45.0,
        "step": 1.0,
        "unit": "%",
        "impacted_case": "p2_case_02 (Financial District Office — 42.8% parking provided)",
        "hint": "Raising CURE commercial office parking from 40% to 45% flags projects providing 40%–44.9%.",
    },
    {
        "parameter_key": "cure_it_ites_mall_multiplex_parking_pct",
        "domain": "04 • Off-Street Parking Percentages (Table-V G.O.143/2024)",
        "parameter_label": "CURE IT/ITES Campus, Shopping Mall (>4000 sq.m) & Multiplex Parking (%)",
        "rule_clause": "Rule 13 Table-V Sl.No.1–2",
        "governing_go": "G.O.Ms.No. 168/2012 Table-V",
        "baseline_value": 60.0,
        "min_realistic": 50.0,
        "max_realistic": 66.0,
        "recommended_sim_value": 64.0,
        "step": 1.0,
        "unit": "%",
        "impacted_case": "p2_case_04 (Kondapur IT Campus — 61.7% parking provided)",
        "hint": "Raising IT/ITES parking from 60% to 64% flags IT campuses providing 61.7%.",
    },
    {
        "parameter_key": "cure_residential_apartment_parking_pct",
        "domain": "04 • Off-Street Parking Percentages (Table-V G.O.143/2024)",
        "parameter_label": "Residential Apartment / Hospital / Institutional Parking (%)",
        "rule_clause": "Rule 13 Table-V Sl.No.4",
        "governing_go": "G.O.Ms.No. 143, MA&UD (24-09-2024)",
        "baseline_value": 30.0,
        "min_realistic": 25.0,
        "max_realistic": 38.0,
        "recommended_sim_value": 35.0,
        "step": 1.0,
        "unit": "%",
        "impacted_case": "p2_case_01 (Madhapur Apartment — 31.9% parking provided)",
        "hint": "Raising apartment parking from 30% to 35% flags apartments providing 31%–34%.",
    },
    # Domain 5: HYDRAA Water Buffers, Cool Roof & Flood RWH
    {
        "parameter_key": "lake_below_10ha_buffer_m",
        "domain": "05 • HYDRAA Water-Body Buffers, Cool Roof & Flood RWH",
        "parameter_label": "Lake / Kunta / Shikam (< 10 Hectares) No-Build Green Buffer",
        "rule_clause": "Rule 3(a)(ii)(3)",
        "governing_go": "G.O.Ms.No. 168/2012 & HYDRAA G.O.99/2024",
        "baseline_value": 9.0,
        "min_realistic": 9.0,
        "max_realistic": 18.0,
        "recommended_sim_value": 15.0,
        "step": 1.0,
        "unit": "m",
        "impacted_case": "p2_case_04 (Kondapur Kunta-Edge IT Campus — 10.0m buffer provided)",
        "hint": "Expanding <10 Ha Kunta buffer from 9.0m to 15.0m flags sites leaving only 10m buffer (and 15m+10m=25m FTL-to-wall!).",
    },
    {
        "parameter_key": "cool_roof_min_sri",
        "domain": "05 • HYDRAA Water-Body Buffers, Cool Roof & Flood RWH",
        "parameter_label": "Telangana Cool Roof Minimum Solar Reflectance Index (SRI)",
        "rule_clause": "Cool Roof Policy Clause 4",
        "governing_go": "G.O.Ms.No. 50, MA&UD (31-03-2023)",
        "baseline_value": 90.0,
        "min_realistic": 88.0,
        "max_realistic": 102.0,
        "recommended_sim_value": 96.0,
        "step": 1.0,
        "unit": "SRI",
        "impacted_case": "p2_case_03 (Kukatpally Commercial — SRI 92 specified)",
        "hint": "Upgrading mandatory Cool Roof SRI from 90 to 96 invalidates standard SRI 92–94 coatings.",
    },
    {
        "parameter_key": "rwh_pit_cum_per_100sqm_roof",
        "domain": "05 • HYDRAA Water-Body Buffers, Cool Roof & Flood RWH",
        "parameter_label": "Rainwater Harvesting Percolation Volume per 100 sq.m Roof",
        "rule_clause": "Rule 15(a)(vii) & Annexure-VI",
        "governing_go": "G.O.Ms.No. 350/2000 & G.O.168/2012",
        "baseline_value": 6.0,
        "min_realistic": 6.0,
        "max_realistic": 12.0,
        "recommended_sim_value": 9.0,
        "step": 0.5,
        "unit": "m3",
        "impacted_case": "p2_case_03 (Kukatpally Commercial — 24 m3 provided on 380 sq.m roof)",
        "hint": "Raising RWH pit requirement from 6.0 to 9.0 m3/100 sq.m raises 380 sq.m roof demand from 22.8 m3 to 34.2 m3.",
    },
    # Domain 6: Newly Gazetted Telangana Net-Zero & EV Mobility Rules (G.O.101 & 102 / 2026)
    {
        "parameter_key": "ev_fast_charging_bays_min_pct",
        "domain": "06 • New Telangana e-Gazette Green & EV Mobility Rules (G.O.101 & 102)",
        "parameter_label": "Minimum Dedicated EV Charging Bays (% of Provided Parking)",
        "rule_clause": "Rule 15(f)(ii) [New Gazette Rule]",
        "governing_go": "G.O.Ms.No. 102, MA&UD (28-11-2026)",
        "baseline_value": 5.0,
        "min_realistic": 5.0,
        "max_realistic": 20.0,
        "recommended_sim_value": 15.0,
        "step": 1.0,
        "unit": "%",
        "impacted_case": "p2_case_01 (Madhapur Apartment — 8.0% EV bays provided)",
        "hint": "Baseline Gazette G.O.102/2026 requires 5.0% (which p2_case_01 passes at 8%); raising to 15% triggers failure.",
    },
    {
        "parameter_key": "rooftop_solar_min_kwp_per_1000sqm_bua",
        "domain": "06 • New Telangana e-Gazette Green & EV Mobility Rules (G.O.101 & 102)",
        "parameter_label": "Minimum On-Site Rooftop Solar PV per 1000 sq.m BUA (Plots >=1500 sq.m)",
        "rule_clause": "Rule 15(i) [New Gazette Rule]",
        "governing_go": "G.O.Ms.No. 101, MA&UD (12-11-2026)",
        "baseline_value": 5.0,
        "min_realistic": 3.0,
        "max_realistic": 15.0,
        "recommended_sim_value": 10.0,
        "step": 0.5,
        "unit": "kWp",
        "impacted_case": "p2_case_04 (Kondapur IT Campus — 75 kWp on 12,000 sq.m BUA = 6.25 kWp/1000)",
        "hint": "Baseline Gazette G.O.101/2026 requires 5.0 kWp/1000 sq.m (60 kWp, passed at 75 kWp); raising to 10.0 kWp requires 120 kWp!",
    },
]

PARAM_META_MAP: Dict[str, Dict[str, Any]] = {p["parameter_key"]: p for p in REGULATORY_MATRIX_CATALOG}


def _default_state() -> Dict[str, Any]:
    return {
        "connected": False,
        "gov_portal_url": GAZETTE_PUBLIC_URL,
        "last_synced_at": None,
        "scraped_orders": [],
        "active_rule_cards": {},  # parameter_key -> {amended_value, previous_value, go_number, issue_date, pdf_url, rule_clause, is_baseline, extraction_layers}
        "sync_logs": [],
    }


def load_gazette_state() -> Dict[str, Any]:
    db_state = db_load_gazette_sync_state()
    if db_state is not None:
        return db_state
    if not GAZETTE_STATE_FILE.exists():
        return _default_state()
    try:
        data = json.loads(GAZETTE_STATE_FILE.read_text(encoding="utf-8"))
        db_save_gazette_sync_state(data)
        return data
    except Exception:
        return _default_state()


def save_gazette_state(state: Dict[str, Any]):
    db_save_gazette_sync_state(state)
    try:
        GAZETTE_STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")
    except Exception:
        pass
    active_count = len([
        1 for c in (state.get("active_rule_cards") or {}).values()
        if state.get("connected") and c.get("is_extraordinary_amendment")
    ])
    METRICS.record_gazette_scrape("connected" if state.get("connected") else "reset", active_count)
    log_json_event(
        "nirmansetu-main-api", "gazette_sync",
        status="connected" if state.get("connected") else "reset",
        orders_count=len(state.get("scraped_orders", [])),
        active_overrides=active_count,
    )


def _refresh_rag_from_state(state: Dict[str, Any]):
    if not state.get("connected"):
        RAG_INDEX.reload_with_dynamic_gazette([])
        return
    extra = []
    for o in state.get("scraped_orders", []):
        extra.append({
            "file": f"LIVE_GAZETTE_{o['go_number'].replace(' ', '_')}.pdf",
            "heading": f"{o['go_number']} (dt {o['issue_date']}) — {o.get('subject_title', 'Gazette Amendment')}",
            "text": o.get("extracted_text", ""),
            "url": o.get("full_pdf_url", ""),
        })
    RAG_INDEX.reload_with_dynamic_gazette(extra)


def _extract_gazette_pdf_two_layer(pdf_bytes: bytes, go_number_hint: str, logs: List[str]) -> Dict[str, Any]:
    """
    2-Layer Gazette G.O. PDF Extractor:
      Layer 1: PyMuPDF digital text & schedule row regex extraction (+ rendered PNG if scanned).
      Layer 2: Gemini API structured JSON extraction of amended rule parameters from official G.O. text/image.
    """
    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages_txt = []
    scanned_pngs = []
    for idx in range(len(pdf)):
        pg = pdf[idx]
        t = pg.get_text("text") or ""
        pages_txt.append(t)
        if len(t.strip()) < 90 and idx < 2:
            pix = pg.get_pixmap(dpi=130)
            scanned_pngs.append({
                "mime_type": "image/png",
                "data": base64.b64encode(pix.tobytes("png")).decode("ascii"),
            })
    pdf.close()

    full_text = "\n".join(pages_txt)
    logs.append(f"Layer-1 PyMuPDF parsed '{go_number_hint}' ({len(full_text)} chars, {len(scanned_pngs)} vision frames).")

    # Layer-1 deterministic parse of official Gazette DCR schedule rows
    layer1_mutations: Dict[str, Dict[str, Any]] = {}
    for m_row in re.finditer(
        r"DCR-CODE:\s*\[([a-z0-9_]+)\]\s*\|\s*EARLIER:\s*([^|\n]+)\|\s*GAZETTED:\s*([\d.]+)",
        full_text,
        flags=re.IGNORECASE,
    ):
        pkey = m_row.group(1).strip()
        if pkey in PARAM_META_MAP:
            meta = PARAM_META_MAP[pkey]
            prev_raw = m_row.group(2).strip()
            amended_num = float(m_row.group(3))
            layer1_mutations[pkey] = {
                "parameter_key": pkey,
                "previous_value": prev_raw,
                "amended_value": amended_num,
                "unit": meta["unit"],
                "rule_clause": meta["rule_clause"],
                "layer_source": "Layer-1 PyMuPDF Schedule Parser",
            }

    # Layer-2 Gemini Regulatory Rule-Card Extractor
    valid_keys_csv = ", ".join(PARAM_META_MAP.keys())
    gemini_prompt = f"""
You are NirmanSetu's Layer-2 Autonomous Telangana Government Order (G.O.) Regulatory Extractor.
Read the official Telangana MA&UD Gazette Order text below and extract all statutory building rule parameter mutations.
Valid parameter_key identifiers: [{valid_keys_csv}].
Return strictly JSON:
{{
  "go_number": "string",
  "issue_date": "string",
  "subject_summary": "string",
  "mutations": [
    {{
      "parameter_key": "one of valid keys",
      "rule_clause": "string",
      "previous_value": "string or number",
      "amended_value": number,
      "unit": "string"
    }}
  ]
}}

OFFICIAL GAZETTE PDF TEXT:
{full_text[:12000]}
"""
    ai_json = call_gemini_json(
        prompt=gemini_prompt,
        inline_images=scanned_pngs if scanned_pngs else None,
        timeout=12.0,
        operation="gazette_rule_extraction",
    )

    merged_mutations: Dict[str, Dict[str, Any]] = dict(layer1_mutations)
    used_gemini_layer2 = False
    if isinstance(ai_json, dict) and isinstance(ai_json.get("mutations"), list):
        used_gemini_layer2 = True
        logs.append(f"Layer-2 Gemini extracted {len(ai_json['mutations'])} JSON rule-card mutation(s) from '{go_number_hint}'.")
        for m_item in ai_json["mutations"]:
            if not isinstance(m_item, dict):
                continue
            pk = str(m_item.get("parameter_key", "")).strip()
            if pk in PARAM_META_MAP and m_item.get("amended_value") is not None:
                try:
                    am_val = float(m_item["amended_value"])
                except Exception:
                    continue
                if not math.isfinite(am_val):
                    continue
                # Cross-verify against Layer-1 table value if Layer-1 also captured it
                if pk in layer1_mutations:
                    am_val = layer1_mutations[pk]["amended_value"]
                merged_mutations[pk] = {
                    "parameter_key": pk,
                    "previous_value": m_item.get("previous_value", PARAM_META_MAP[pk]["baseline_value"]),
                    "amended_value": am_val,
                    "unit": PARAM_META_MAP[pk]["unit"],
                    "rule_clause": m_item.get("rule_clause") or PARAM_META_MAP[pk]["rule_clause"],
                    "layer_source": "Layer-1 PyMuPDF + Layer-2 Gemini Verified",
                }
    else:
        logs.append(f"Layer-2 Gemini offline/skipped on '{go_number_hint}'; using deterministic Layer-1 PyMuPDF schedule values.")

    return {
        "full_text": full_text,
        "used_gemini_layer2": used_gemini_layer2,
        "mutations": list(merged_mutations.values()),
    }


def _gazette_get(portal_base_url: str, path: str, timeout: float = 30.0) -> httpx.Response:
    if not portal_base_url:
        from fastapi.testclient import TestClient
        from .gov_gazette_portal import gov_app
        with TestClient(gov_app) as client:
            return client.get(path)
    return httpx.get(f"{portal_base_url}{path}", timeout=timeout)


def _gazette_post(
    portal_base_url: str,
    path: str,
    json_body: Optional[Dict[str, Any]] = None,
    headers: Optional[Dict[str, str]] = None,
    timeout: float = 30.0,
) -> httpx.Response:
    if not portal_base_url:
        from fastapi.testclient import TestClient
        from .gov_gazette_portal import gov_app
        with TestClient(gov_app) as client:
            return client.post(path, json=json_body, headers=headers or {})
    return httpx.post(f"{portal_base_url}{path}", json=json_body, headers=headers or {}, timeout=timeout)


def connect_and_scrape_gazette(portal_base_url: str = GOV_PORTAL_BASE_URL) -> Dict[str, Any]:
    """
    Scrapes the live HTML Gazette table at `portal_base_url/gazette`, downloads every official G.O. PDF,
    runs the 2-Layer Extractor, compiles active JSON rule cards, and updates RAG_INDEX.
    """
    prev_state = load_gazette_state()
    public_url = GAZETTE_PUBLIC_URL if portal_base_url == GOV_PORTAL_BASE_URL else portal_base_url
    cached_by_sha = {o["sha256"]: o for o in prev_state.get("scraped_orders", []) if o.get("sha256")}
    logs: List[str] = []
    ts = datetime.now().strftime("%H:%M:%S")
    logs.append(f"[{ts}] HTTP GET {portal_base_url or '(in-process)'}/gazette — Scraping Telangana MA&UD e-Gazette HTML DOM...")

    resp = _gazette_get(portal_base_url, "/gazette", timeout=75.0)
    resp.raise_for_status()
    html = resp.text
    logs.append(f"[{ts}] Received HTML Gazette Register ({len(html):,} bytes, HTTP {resp.status_code}).")

    # Parse <tr class="gazette-row" ...> blocks from HTML DOM
    row_blocks = re.findall(r'<tr class="gazette-row"[^>]*>.*?</tr>', html, flags=re.DOTALL)
    if not row_blocks:
        raise ValueError("The Gazette register contains no readable orders.")
    logs.append(f"[{ts}] Discovered {len(row_blocks)} published Government Order row(s) in #gazette-register.")

    scraped_orders: List[Dict[str, Any]] = []
    for block in row_blocks:
        go_id = (re.search(r'data-go-id="([^"]+)"', block) or [None, ""])[1]
        go_num = unescape((re.search(r'data-go-number="([^"]+)"', block) or [None, "G.O.Ms.No."])[1])
        iss_dt = (re.search(r'data-issue-date="([^"]+)"', block) or [None, "2026"])[1]
        sha = (re.search(r'data-sha256="([^"]+)"', block) or [None, ""])[1]
        is_base = ((re.search(r'data-is-baseline="([^"]+)"', block) or [None, "true"])[1]).lower() == "true"
        pdf_rel = unescape((re.search(r'class="gazette-pdf-link"\s+href="([^"]+)"', block) or [None, ""])[1])
        subj_m = re.search(r'font-size:13px;line-height:1\.4;">([^<]+)</div>', block)
        subj = unescape(subj_m.group(1).strip()) if subj_m else go_num

        if not pdf_rel.startswith("/gazette/pdfs/"):
            raise ValueError("The Gazette order is missing a PDF link.")
        full_pdf_url = f"{public_url}{pdf_rel}"

        if sha and sha in cached_by_sha:
            logs.append(f"[{ts}] SHA-256 cache hit for {go_num} ({sha}) — reusing verified JSON rule cards.")
            scraped_orders.append({**cached_by_sha[sha], "full_pdf_url": full_pdf_url})
            continue

        logs.append(f"[{ts}] Downloading official Gazette PDF: {full_pdf_url} ...")
        pdf_resp = _gazette_get(portal_base_url, pdf_rel, timeout=15.0)
        pdf_resp.raise_for_status()

        ext = _extract_gazette_pdf_two_layer(pdf_resp.content, go_num, logs)
        scraped_orders.append({
            "go_id": go_id,
            "go_number": go_num,
            "issue_date": iss_dt,
            "sha256": sha,
            "is_baseline": is_base,
            "subject_title": subj,
            "full_pdf_url": full_pdf_url,
            "used_gemini_layer2": ext["used_gemini_layer2"],
            "mutations": ext["mutations"],
            "extracted_text": ext["full_text"][:5000],
        })

    # Apply orders from oldest to newest so latest Extraordinary G.O. wins (Lex Posterior Derogat Priori!)
    active_cards: Dict[str, Dict[str, Any]] = {}
    for order in reversed(scraped_orders):
        for mut in order.get("mutations", []):
            pk = mut["parameter_key"]
            meta = PARAM_META_MAP.get(pk)
            if not meta:
                continue
            am_val = float(mut["amended_value"])
            is_modified_from_baseline = abs(am_val - float(meta["baseline_value"])) > 1e-5
            active_cards[pk] = {
                "parameter_key": pk,
                "parameter_label": meta["parameter_label"],
                "amended_value": am_val,
                "baseline_value": float(meta["baseline_value"]),
                "previous_value": mut.get("previous_value", meta["baseline_value"]),
                "unit": meta["unit"],
                "rule_clause": mut.get("rule_clause", meta["rule_clause"]),
                "go_number": order["go_number"],
                "issue_date": order["issue_date"],
                "pdf_url": order["full_pdf_url"],
                "is_extraordinary_amendment": (not order.get("is_baseline", True)) or is_modified_from_baseline,
                "extraction_layer": mut.get("layer_source", "2-Layer AI"),
            }

    logs.append(f"[{ts}] Compiled {len(active_cards)} active JSON Rule Overlay Card(s) & hot-reloaded RAG index.")

    new_state = {
        "connected": True,
        "gov_portal_url": public_url,
        "last_synced_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        "scraped_orders": scraped_orders,
        "active_rule_cards": active_cards,
        "sync_logs": (logs + prev_state.get("sync_logs", []))[:35],
    }
    save_gazette_state(new_state)
    _refresh_rag_from_state(new_state)
    return new_state


def publish_lab_amendments_and_sync(
    parameter_updates: Dict[str, float],
    custom_go_number: Optional[str] = None,
    portal_base_url: str = GOV_PORTAL_BASE_URL,
) -> Dict[str, Any]:
    """
    Takes edited parameter values from the Regulatory Lab, publishes an official signed G.O. PDF
    onto the Telangana e-Gazette Government Website (Port 8001), and runs the live 2-Layer Web Scraper.
    """
    current_state = connect_and_scrape_gazette(portal_base_url)
    active_cards = current_state.get("active_rule_cards", {})

    amendment_rows = []
    changed_labels = []
    for pk, new_val in parameter_updates.items():
        if pk not in PARAM_META_MAP:
            continue
        meta = PARAM_META_MAP[pk]
        curr_val = active_cards.get(pk, {}).get("amended_value", meta["baseline_value"])
        if abs(float(new_val) - float(curr_val)) < 1e-6:
            continue
        amendment_rows.append({
            "parameter_key": pk,
            "rule_clause": meta["rule_clause"],
            "parameter_label": meta["parameter_label"],
            "previous_value": f"{curr_val}",
            "amended_value": f"{new_val}",
            "unit": meta["unit"],
            "supersedes_citation": meta["governing_go"],
        })
        changed_labels.append(f"{meta['parameter_label']} ({curr_val} -> {new_val} {meta['unit']})")

    if not amendment_rows:
        return current_state

    seq_num = 115 + len([o for o in current_state.get("scraped_orders", []) if not o.get("is_baseline")])
    go_no = custom_go_number or f"G.O.Ms.No. {seq_num}, MA&UD"
    today_str = datetime.now().strftime("%d-%m-%Y")

    pub_payload = {
        "go_number": go_no,
        "issue_date": today_str,
        "department_branch": "Municipal Administration & Urban Development (Plg.III) Department",
        "subject_title": f"Extraordinary Building Rules Amendment — {', '.join(changed_labels[:2])}" + (f" (+{len(changed_labels)-2} more)" if len(changed_labels) > 2 else ""),
        "abstract_text": (
            f"Municipal Administration & Urban Development Department — Telangana Building Rules — "
            f"Revision of {len(amendment_rows)} statutory scrutiny norm(s) across Core Urban Region (GHMC, Cyberabad MC, "
            f"Malkajgiri MC), HMDA and FCDA — Extraordinary Notification — Orders — Issued."
        ),
        "references_read": [
            "G.O.Ms.No. 168, MA&UD Department, dated 07.04.2012.",
            "G.O.Ms.No. 95, MA&UD Department, dated 21.03.2026.",
            "TGFD Circular Memo Rc.No. 3455/MSB/2026, dated 07.10.2026.",
            f"Technical Scrutiny Review Committee Proposal dated {today_str}.",
        ],
        "preamble_paragraphs": [
            "Whereas Government have periodically reviewed urban infrastructure carrying capacity, fire life-safety, HYDRAA lake protection buffers, and net-zero sustainability targets across the Hyderabad Metropolitan Region;",
            "And whereas after detailed technical appraisal, Government have decided to revise the statutory building scrutiny thresholds set out in the Notification Schedule below with immediate effect:",
        ],
        "amendments": amendment_rows,
    }

    pub_resp = _gazette_post(
        portal_base_url, "/api/gov/publish", json_body=pub_payload,
        headers={"X-Gazette-Key": GAZETTE_WRITE_KEY}, timeout=15.0,
    )
    pub_resp.raise_for_status()

    # Now immediately scrape the updated Government Website HTML & PDF via 2-Layer Extractor!
    return connect_and_scrape_gazette(portal_base_url)


def disconnect_and_reset_gazette(
    portal_base_url: str = GOV_PORTAL_BASE_URL, *, require_remote: bool = False
) -> Dict[str, Any]:
    """Resets the dummy Telangana e-Gazette Portal to baseline and disconnects NirmanSetu back to pure Phase-1 baseline."""
    try:
        response = _gazette_post(
            portal_base_url,
            "/api/gov/reset",
            headers={"X-Gazette-Key": GAZETTE_WRITE_KEY},
            timeout=75.0 if require_remote else 3.0,
        )
        response.raise_for_status()
    except (httpx.ConnectError, httpx.ConnectTimeout):
        if require_remote:
            raise
    reset_state = _default_state()
    reset_state["sync_logs"] = [
        f"[{datetime.now().strftime('%H:%M:%S')}] Disconnected from Gazette Sandbox & restored NirmanSetu to pure Phase-1 statutory baseline."
    ]
    save_gazette_state(reset_state)
    _refresh_rag_from_state(reset_state)
    return reset_state


def get_matrix_with_live_values() -> Dict[str, Any]:
    state = load_gazette_state()
    cards = state.get("active_rule_cards", {})
    connected = state.get("connected", False)
    enriched = []
    for item in REGULATORY_MATRIX_CATALOG:
        pk = item["parameter_key"]
        card = cards.get(pk) if connected else None
        curr_val = card["amended_value"] if card else item["baseline_value"]
        enriched.append({
            **item,
            "current_active_value": curr_val,
            "active_go_number": card["go_number"] if card else item["governing_go"],
            "active_pdf_url": card["pdf_url"] if card else None,
            "is_amended_live": bool(card and card.get("is_extraordinary_amendment")),
        })
    return {
        "connected": connected,
        "gov_portal_url": state.get("gov_portal_url", GAZETTE_PUBLIC_URL),
        "last_synced_at": state.get("last_synced_at"),
        "scraped_orders": state.get("scraped_orders", []),
        "sync_logs": state.get("sync_logs", []),
        "matrices": enriched,
    }


# Initialize RAG if previously connected on disk
_init_st = load_gazette_state()
if _init_st.get("connected"):
    _refresh_rag_from_state(_init_st)
