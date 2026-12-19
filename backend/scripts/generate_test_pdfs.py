"""
Generates authentic, multi-page (8 pages per instrument, centered statutory margins, serif G.O. typography)
Telangana Municipal Building Permit submission PDF bundles with embedded WGS84 Geo-Satellite coordinates:
  1. 10 Phase-1 Hyderabad test-case folders under test_inputs/input_01..input_10
  2. 4 Phase-2 Before-PASS / After-FAIL folders under phase2_test_inputs/p2_case_01..04
"""

import json
from pathlib import Path
import sys
import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from backend.geo_coordinates import resolve_site_lat_lng
from backend.phase2_presets import PHASE2_TEST_CASES
from backend.presets import PRESET_DEFINITIONS
from backend.rules_data import statutory_road_width_m
from backend.schemas import ComplianceEvaluationRequest

OUT_PHASE1 = ROOT / "test_inputs"
OUT_PHASE2 = ROOT / "phase2_test_inputs"

PAGES_PER_DOC = 8


def _draw_gov_page_frame(
    pg: fitz.Page,
    dept_title: str,
    doc_title: str,
    docket_ref: str,
    page_num: int,
    total_pages: int = PAGES_PER_DOC,
    accent=(0.10, 0.22, 0.16),
):
    """Draws an authentic Telangana Government / Municipal submission frame with generous top & bottom whitespace."""
    # Subtle outer statutory border
    pg.draw_rect(fitz.Rect(28, 28, 567, 814), color=(0.76, 0.74, 0.68), fill=None, width=0.6)

    # Spacious top letterhead region (centered classic serif style)
    pg.insert_text((192, 62), "GOVERNMENT OF TELANGANA", fontsize=9.2, fontname="tibo", color=accent)
    pg.insert_text((135, 76), dept_title, fontsize=7.6, fontname="tiro", color=(0.25, 0.25, 0.25))
    pg.draw_line((68, 86), (527, 86), color=accent, width=1.1)
    pg.draw_line((68, 89), (527, 89), color=(0.70, 0.52, 0.18), width=0.5)

    # Subtle diagonal official watermark in background
    pg.insert_text((155, 445), "TELANGANA MA&UD", fontsize=30, fontname="tibo", color=(0.94, 0.94, 0.92))

    # Document title line (centered)
    pg.insert_text((74, 114), doc_title, fontsize=9.6, fontname="tibo", color=(0.12, 0.12, 0.12))
    pg.insert_text((74, 127), f"Docket / File Ref: {docket_ref}   |   Statutory Submission Instrument", fontsize=7.2, fontname="tiro", color=(0.40, 0.40, 0.40))

    # Spacious bottom footer margin
    pg.draw_line((68, 756), (527, 756), color=(0.76, 0.74, 0.68), width=0.6)
    pg.insert_text((74, 772), f"Generated for Official Pre-Scrutiny Verification (NirmanSetu / BuildNow)", fontsize=6.8, fontname="tiro", color=(0.45, 0.45, 0.45))
    pg.insert_text((455, 772), f"Page {page_num} of {total_pages}", fontsize=7.3, fontname="tibo", color=(0.25, 0.25, 0.25))
    pg.insert_text((74, 784), "Note: Preserve official margins and stamps. Digitally readable vector PDF per G.O.Ms.No. 168 & G.O.Ms.No. 95.", fontsize=6.5, fontname="tiro", color=(0.50, 0.50, 0.50))


def _write_centered_kv_table(pg: fitz.Page, y_start: float, rows: list, section_title: str) -> float:
    """Writes statutory Key: Value schedule inside the centered content box (leaving generous top & bottom space)."""
    y = max(y_start, 185.0)
    # Centered content box backing
    box_h = max(60.0, 28.0 + len(rows) * 16.5)
    pg.draw_rect(fitz.Rect(74, y - 16, 521, min(y + box_h, 690)), color=(0.82, 0.80, 0.75), fill=(0.992, 0.990, 0.980), width=0.6)

    pg.insert_text((88, y), section_title, fontsize=8.8, fontname="tibo", color=(0.10, 0.22, 0.16))
    y += 5
    pg.draw_line((88, y), (507, y), color=(0.10, 0.22, 0.16), width=0.7)
    y += 16

    for k, v in rows:
        pg.insert_text((92, y), f"{k}: {v}", fontsize=8.1, fontname="tiro", color=(0.10, 0.10, 0.10))
        y += 16.0
        if y > 670:
            break
    return y + 14


def _write_centered_prose_block(pg: fitz.Page, title: str, paragraphs: list, signature_block: str = ""):
    """Writes formal government prose centered vertically in the middle of the page."""
    y = 225.0
    pg.insert_text((84, y), title, fontsize=9.4, fontname="tibo", color=(0.10, 0.22, 0.16))
    y += 6
    pg.draw_line((84, y), (511, y), color=(0.70, 0.52, 0.18), width=0.6)
    y += 22

    for para in paragraphs:
        rect = fitz.Rect(84, y, 511, y + 110)
        pg.insert_textbox(rect, para, fontsize=8.6, fontname="tiro", color=(0.14, 0.14, 0.14), align=fitz.TEXT_ALIGN_JUSTIFY)
        y += max(42.0, (len(para) / 86.0) * 14.5 + 16.0)
        if y > 600:
            break

    if signature_block:
        pg.draw_rect(fitz.Rect(310, 560, 508, 636), color=(0.75, 0.72, 0.65), fill=(0.985, 0.98, 0.96), width=0.5)
        pg.insert_textbox(
            fitz.Rect(320, 570, 498, 628),
            signature_block,
            fontsize=7.6,
            fontname="tibo",
            color=(0.18, 0.20, 0.18),
            align=fitz.TEXT_ALIGN_CENTER,
        )


def _draw_site_diagram_centered(pg: fitz.Page, req: ComplianceEvaluationRequest, lat: float, lng: float):
    plot = req.plot
    b = req.building
    y_top = 210
    box = fitz.Rect(74, y_top, 521, y_top + 295)
    pg.draw_rect(box, color=(0.70, 0.68, 0.62), fill=(0.985, 0.982, 0.960), width=0.9)
    pg.insert_text((88, y_top + 20), "SCHEMATIC CAD SITE PLAN, SETBACK ENVELOPE & DGPS PIN", fontsize=8.4, fontname="tibo", color=(0.12, 0.22, 0.16))
    pg.insert_text((88, y_top + 33), f"Center WGS84 Coordinates: {lat:.6f} N, {lng:.6f} E  |  Survey: {plot.survey_no}", fontsize=7.5, fontname="tiro", color=(0.35, 0.35, 0.35))

    pw, pd = max(plot.plot_width_m, 4.0), max(plot.plot_depth_m, 4.0)
    scale = min(310.0 / pw, 155.0 / pd)
    draw_w = pw * scale
    draw_d = pd * scale
    ox = 297.5 - draw_w / 2.0
    oy = y_top + 60

    plot_rect = fitz.Rect(ox, oy, ox + draw_w, oy + draw_d)
    pg.draw_rect(plot_rect, color=(0.10, 0.23, 0.17), fill=(0.91, 0.95, 0.92), width=1.4)

    if plot.abuts_water_body and plot.water_buffer_provided_m > 0:
        bh = min(draw_d * 0.28, max(12.0, plot.water_buffer_provided_m * scale * 0.6))
        pg.draw_rect(fitz.Rect(ox, oy, ox + draw_w, oy + bh), color=(0.12, 0.42, 0.65), fill=(0.82, 0.91, 0.97), width=0.8)
        pg.insert_text((ox + 6, oy + 10), f"WATER BODY BUFFER ({plot.water_buffer_provided_m:.0f}m)", fontsize=6.4, fontname="hebo", color=(0.08, 0.30, 0.50))

    fl = min(draw_w * 0.35, b.side1_setback_m * scale)
    fr = min(draw_w * 0.35, b.side2_setback_m * scale)
    ff = min(draw_d * 0.35, b.front_setback_m * scale)
    fb = min(draw_d * 0.35, b.rear_setback_m * scale)
    bldg_rect = fitz.Rect(ox + fl, oy + fb, ox + draw_w - fr, oy + draw_d - ff)
    pg.draw_rect(bldg_rect, color=(0.15, 0.30, 0.22), fill=(0.76, 0.85, 0.78), width=1.2)
    cx = (bldg_rect.x0 + bldg_rect.x1) / 2.0
    cy = (bldg_rect.y0 + bldg_rect.y1) / 2.0
    pg.insert_text((cx - 28, cy - 2), f"HT: {b.total_physical_height_m:.1f}m", fontsize=7.0, fontname="hebo", color=(0.1, 0.2, 0.14))
    pg.insert_text((cx - 30, cy + 8), f"BUA: {b.total_habitable_bua_sqm:.0f}m2", fontsize=6.5, fontname="helv", color=(0.15, 0.25, 0.19))

    road_rect = fitz.Rect(ox - 30, oy + draw_d + 2, ox + draw_w + 30, oy + draw_d + 30)
    pg.draw_rect(road_rect, color=(0.45, 0.45, 0.45), fill=(0.86, 0.86, 0.84), width=0.8)
    rd_m = statutory_road_width_m(plot.road_width_value, plot.road_width_unit)
    pg.insert_text((ox + draw_w / 2.0 - 65, oy + draw_d + 19), f"ABUTTING ROAD: {plot.road_width_value:.0f} {plot.road_width_unit} ({rd_m:.1f}m)", fontsize=7.0, fontname="hebo", color=(0.2, 0.2, 0.2))


def _new_framed_doc(dept_title: str, doc_title: str, docket_ref: str, accent=(0.10, 0.22, 0.16)):
    doc = fitz.open()
    for pno in range(1, PAGES_PER_DOC + 1):
        pg = doc.new_page(width=595, height=842)
        _draw_gov_page_frame(pg, dept_title, doc_title, docket_ref, pno, PAGES_PER_DOC, accent)
    return doc


def generate_bundle(folder_dir: Path, req: ComplianceEvaluationRequest, guide_lines: list):
    plot = req.plot
    b = req.building
    xdoc = req.cross_doc
    uploaded = {d.upper() for d in b.uploaded_documents}
    lat, lng = resolve_site_lat_lng(plot.latitude, plot.longitude, plot.locality, plot.revenue_village, plot.mandal)
    plot.latitude = lat
    plot.longitude = lng
    folder_dir.mkdir(parents=True, exist_ok=True)
    docket_id = f"TG/MAUD/2026/{plot.application_id or folder_dir.name[:8].upper()}"

    # =========================================================================
    # 1. Architectural Building Plan & Area Statement PDF (8 Pages)
    # =========================================================================
    d1 = _new_framed_doc(
        "Municipal Administration & Urban Development — BuildNow Pre-DCR Drawing",
        "01. ARCHITECTURAL BUILDING PLAN & AREA STATEMENT",
        f"{docket_id}/ARCH",
    )
    p1 = [d1[i] for i in range(PAGES_PER_DOC)]
    _write_centered_prose_block(
        p1[0],
        "COVER SHEET & ARCHITECTURAL SUBMISSION MEMORANDUM",
        [
            f"Submitted in accordance with Telangana Building Rules (G.O.Ms.No. 168, MA&UD, dt. 07-04-2012) as amended through G.O.Ms.No. 95 (dt. 21-03-2026) and Circular Memo Rc.No. 3455/MSB/2026 for the proposed construction at {plot.locality}, {plot.revenue_village} Village, {plot.mandal} Mandal.",
            f"Applicant / Owner: {plot.applicant_name}. Survey No.: {xdoc.arch_plan_survey_no or plot.survey_no}. Geo-Tagged Satellite Coordinates (WGS84): {lat:.6f} N, {lng:.6f} E.",
            "This 8-page dossier preserves standard municipal docket margins, schedules, vertical envelope matrices, parking statements, and schematic CAD site plan extracts for digital single-window scrutiny.",
        ],
        signature_block="CERTIFIED BY\nLicensed Technical Personnel (LTP)\nBuildNow Reg. No: TG-LTP-2026-4412\nDigital Sign Verified",
    )
    _write_centered_kv_table(p1[1], 210, [
        ("Project Title", plot.project_title),
        ("Applicant Name", plot.applicant_name),
        ("Locality", plot.locality),
        ("Revenue Village", plot.revenue_village),
        ("Mandal", plot.mandal),
        ("Survey No.", xdoc.arch_plan_survey_no or plot.survey_no),
        ("Master Plan Zone", plot.master_plan_zone),
        ("Layout Status", plot.layout_status),
        ("Geo-Coordinate Latitude (WGS84)", f"{lat:.6f}"),
        ("Geo-Coordinate Longitude (WGS84)", f"{lng:.6f}"),
        ("Gross Plot Area (sq.m)", f"{plot.gross_plot_area_sqm:.2f}"),
        ("Net Plot Area (sq.m)", f"{(plot.net_plot_area_sqm or plot.gross_plot_area_sqm):.2f}"),
        ("Road Widening Surrender (sq.m)", f"{plot.road_widening_surrender_sqm:.2f}"),
        ("Plot Width (m)", f"{plot.plot_width_m:.2f}"),
        ("Plot Depth (m)", f"{plot.plot_depth_m:.2f}"),
        ("Declared Road Width Value", f"{plot.road_width_value:.1f}"),
        ("Declared Road Width Unit", plot.road_width_unit),
        ("7m Service Road Provided", "Yes" if plot.provides_7m_service_road else "No"),
        ("Water Body Type", plot.water_body_type),
        ("Water Buffer Provided (m)", f"{plot.water_buffer_provided_m:.1f}"),
        ("FTL to Building Wall Distance (m)", f"{plot.distance_from_water_body_ftl_to_building_m}" if plot.distance_from_water_body_ftl_to_building_m is not None else "N/A"),
    ], "SECTION A: SITE, APPROACH ROAD & GEO-COORDINATE SCHEDULE")

    _write_centered_kv_table(p1[2], 225, [
        ("Occupancy Category", b.occupancy_category),
        ("Novel Use Description", b.novel_use_description or "N/A"),
        ("Above-Ground Habitable Floors", str(b.above_ground_habitable_floors)),
        ("Total Above-Ground Floors Incl. Podium", str(b.total_above_ground_floors_incl_podium) if b.total_above_ground_floors_incl_podium is not None else "N/A"),
        ("Number of Cellars", str(b.num_cellars)),
        ("Has Stilt Floor", "Yes" if b.has_stilt_floor else "No"),
        ("Stilt Height (m)", f"{b.stilt_height_m:.2f}"),
        ("Has Podium Parking", "Yes" if b.has_podium_parking else "No"),
        ("Podium Floors", str(b.podium_floors_count)),
        ("Podium Height (m)", f"{b.podium_height_m:.2f}"),
        ("Podium Setback (m)", f"{b.podium_setback_all_round_m:.2f}"),
        ("Tower Step-Back (m)", f"{b.tower_stepback_from_podium_edge_m:.2f}"),
        ("Height Excl. Stilt/Podium (m)", f"{b.height_excl_stilt_or_podium_m:.2f}"),
        ("Total Physical Height (m)", f"{b.total_physical_height_m:.2f}"),
        ("Building Length (m)", f"{b.building_length_m:.2f}"),
    ], "SECTION B: VERTICAL ENVELOPE & FLOOR CONFIGURATION")

    _write_centered_kv_table(p1[3], 200, [
        ("Plinth Ground Coverage (sq.m)", f"{b.plinth_ground_coverage_sqm:.2f}"),
        ("Rooftop Area (sq.m)", f"{(b.rooftop_area_sqm if b.rooftop_area_sqm is not None else b.plinth_ground_coverage_sqm):.2f}"),
        ("Total Habitable BUA (sq.m)", f"{b.total_habitable_bua_sqm:.2f}"),
        ("Commercial Component BUA (sq.m)", f"{b.commercial_component_bua_sqm:.2f}"),
        ("Residential Component BUA (sq.m)", f"{b.residential_component_bua_sqm:.2f}"),
        ("BUA Up to 15m (sq.m)", f"{b.bua_up_to_15m_sqm:.2f}"),
        ("BUA >15m to 17 Floors (sq.m)", f"{b.bua_gt_15m_to_17_floors_sqm:.2f}"),
        ("BUA Above 17 Floors (sq.m)", f"{b.bua_above_17_floors_sqm:.2f}"),
        ("BUA Floors 11 to 20 (sq.m)", f"{b.bua_floors_11_to_20_sqm:.2f}"),
        ("BUA Above 20 Floors (sq.m)", f"{b.bua_above_20_floors_sqm:.2f}"),
        ("Front Setback (m)", f"{b.front_setback_m:.2f}"),
        ("Rear Setback (m)", f"{b.rear_setback_m:.2f}"),
        ("Side-1 Setback (m)", f"{b.side1_setback_m:.2f}"),
        ("Side-2 Setback (m)", f"{b.side2_setback_m:.2f}"),
        ("Tot-Lot Area (sq.m)", f"{b.tot_lot_area_sqm:.2f}"),
        ("Tot-Lot Min Width (m)", f"{b.tot_lot_min_width_m:.2f}"),
        ("Provided Parking Area (sq.m)", f"{b.provided_parking_area_sqm:.2f}"),
        ("Visitors Parking (sq.m)", f"{b.visitors_parking_area_sqm:.2f}"),
        ("Cellar Setback (m)", f"{b.cellar_setback_from_boundary_m:.2f}"),
        ("Shared Continuous Basement Across Owners", "Yes" if b.has_shared_continuous_basement_across_owners else "No"),
        ("Uses TDR", "Yes" if b.uses_tdr else "No"),
        ("TDR Submitted at Permit (sq.m)", f"{b.tdr_submitted_at_permit_sqm:.2f}"),
    ], "SECTION C: BUA SLABS, SETBACKS, PARKING & MANDATORY TDR")

    _draw_site_diagram_centered(p1[4], req, lat, lng)

    _write_centered_prose_block(
        p1[5],
        "SECTION D: ARCHITECTURAL VENTILATION, CORRIDOR & EGRESS NOTES",
        [
            "All habitable rooms conform to minimum window opening area of 10% of floor area (or 12.5% for kitchens) under National Building Code (NBC) 2016 Part-3 and Telangana Building Rules Rule 12.",
            f"Proposed staircase flight clear width is {b.staircase_width_m:.2f} m with handrails and emergency lighting risers connected to backup power supply.",
            "External peripheral open spaces shall remain strictly free of permanent projections except permissible sunshades (chajjas) not exceeding 0.60 m.",
        ],
    )
    _write_centered_prose_block(
        p1[6],
        "SECTION E: 10% MUNICIPAL MORTGAGE & OCCUPANCY CONDITIONS",
        [
            "As mandated by Rule 25 of G.O.Ms.No. 168/2012, where applicable, 10% of the total permissible built-up area shall be mortgaged in favor of the Municipal Commissioner / Sanctioning Authority prior to permit release.",
            "The mortgaged area shall be reconveyed strictly upon issuance of the final Occupancy Certificate confirming zero unauthorized floor or setback deviations.",
        ],
    )
    _write_centered_prose_block(
        p1[7],
        "ARCHITECTURAL PLAN ENDORSEMENT & SCRUTINY CHECKLIST",
        [
            f"We hereby certify that the drawings submitted for {plot.project_title} (WGS84: {lat:.6f} N, {lng:.6f} E) accurately reflect site dimensions, abutting road width, and proposed setbacks.",
            "Any misrepresentation or deviation detected during post-verification plinth inspection shall render the building permission liable for revocation under Section 174 of the Telangana Municipalities Act, 2019.",
        ],
        signature_block="JOINT DECLARATION\nOwner / Applicant & Architect\n(Endorsed for BuildNow Filing)",
    )
    d1.save(folder_dir / "01_Architectural_Building_Plan.pdf")
    d1.close()

    # =========================================================================
    # 2. Registered Sale Deed & Link Documents PDF (8 Pages)
    # =========================================================================
    d2 = _new_framed_doc(
        "Registration & Stamps Department (IGRS Telangana) — Sub-Registrar Office",
        "02. REGISTERED SALE DEED, LINK CHAIN & ENCUMBRANCE CERTIFICATE",
        f"{docket_id}/IGRS",
        accent=(0.38, 0.24, 0.14),
    )
    p2 = [d2[i] for i in range(PAGES_PER_DOC)]
    _write_centered_prose_block(
        p2[0],
        "DEED OF ABSOLUTE CONVEYANCE (STAMP PAPER COVER SHEET)",
        [
            "This Deed of Absolute Sale executed under the Indian Registration Act, 1908 witnesses absolute transfer of marketable title, easementary approach rights, and peaceful possession of the Schedule Property detailed on Page 2 herein.",
            f"Jurisdiction: Sub-Registrar Office serving {plot.revenue_village}, {plot.mandal} Mandal, {plot.district} District, Telangana State.",
            "Stamp duty, transfer duty, and registration fees duly remitted via IGRS Cyber-Treasury e-Challan.",
        ],
        signature_block="SUB-REGISTRAR SEAL\nIGRS Telangana\nDocument Registered & Indexed",
    )
    _write_centered_kv_table(p2[1], 235, [
        ("Document Type", "Registered Sale Deed (Absolute Conveyance)"),
        ("Purchaser / Owner", xdoc.sale_deed_owner_name or plot.applicant_name),
        ("Survey No.", xdoc.sale_deed_survey_no or plot.survey_no),
        ("Plot No.", plot.plot_no),
        ("Revenue Village", plot.revenue_village),
        ("Mandal", plot.mandal),
        ("District", plot.district),
        ("Registration Date", xdoc.sale_deed_registration_date or plot.registered_sale_deed_date),
        ("Plot Area (sq.m)", f"{(xdoc.sale_deed_plot_area_sqm or plot.gross_plot_area_sqm):.2f}"),
        ("Abutting Road Width (ft)", f"{(xdoc.sale_deed_road_width_ft or 30.0):.1f}"),
        ("SRO Basic Value (INR/sq.yd)", f"{plot.sro_basic_value_inr_per_sqyd:.0f}"),
        ("Layout Classification", plot.layout_status),
    ], "SCHEDULE OF IMMOVABLE PROPERTY")

    _write_centered_kv_table(p2[2], 295, [
        ("Boundary South", f"{(xdoc.sale_deed_road_width_ft or 30.0):.0f} ft wide road"),
        ("Link Documents", "13-year ownership chain link deeds enclosed" if "LINK_DOCUMENTS" in uploaded else "Not enclosed"),
        ("Encumbrance Certificate", "EC No. HYD-2026-99184 — NIL Encumbrance" if "ENCUMBRANCE_CERTIFICATE" in uploaded else "Not enclosed"),
    ], "BOUNDARIES, LINK DEEDS & ENCUMBRANCE CERTIFICATE")

    for i, heading in enumerate([
        "COVENANTS OF TITLE, INDEMNITY & PEACEFUL POSSESSION",
        "SECTION 22-A PROHIBITED PROPERTY VERIFICATION EXTRACT",
        "13-YEAR OWNERSHIP LINK DOCUMENT SUMMARY TABLE",
        "CHALLAN & STAMP DUTY PAYMENT ACKNOWLEDGEMENT",
        "WITNESS ATTESTATION & THUMB IMPRESSION RECORD",
    ], start=3):
        _write_centered_prose_block(
            p2[i],
            heading,
            [
                f"Official SRO verification confirms Schedule Property {plot.plot_no} in {plot.survey_no}, {plot.revenue_village} Village, standing in the name of {xdoc.sale_deed_owner_name or plot.applicant_name}.",
                "Verified against Bhu Bharati / Dharani digital Record of Rights and Section 22-A Government, Assigned, Inam, Waqf, and Endowment prohibited registries.",
                "Retained inside the official 8-page conveyance docket for cross-document reconciliation during building plan scrutiny.",
            ],
        )
    d2.save(folder_dir / "02_Registered_Sale_Deed.pdf")
    d2.close()

    # =========================================================================
    # 3. Survey Sketch, Location Plan & Geo-Tagged Site Photo PDF (8 Pages)
    # =========================================================================
    d3 = _new_framed_doc(
        "Survey, Settlement & Land Records Department — DGPS Field Survey Wing",
        "03. SURVEY SKETCH, LOCATION PLAN & GEO-TAGGED SITE REPORT",
        f"{docket_id}/SURV",
        accent=(0.14, 0.28, 0.42),
    )
    p3 = [d3[i] for i in range(PAGES_PER_DOC)]
    _write_centered_prose_block(
        p3[0],
        "LICENSED SURVEYOR DGPS BOUNDARY CERTIFICATION",
        [
            f"Physical total-station and DGPS survey completed for {plot.plot_no}, {plot.survey_no}, {plot.locality} ({plot.revenue_village} Village, {plot.mandal} Mandal).",
            f"Recorded WGS84 Satellite Pin: Latitude {lat:.6f} N, Longitude {lng:.6f} E. Verified against village cadastral tippon, TSLR records (where applicable), and HMDA/GHMC Master Plan overlays.",
        ],
        signature_block="SURVEYOR ATTESTATION\nLicensed DGPS Surveyor\nCode: TG-SSLR-2026-109",
    )
    _write_centered_kv_table(p3[1], 215, [
        ("Survey No.", xdoc.survey_plan_survey_no or plot.survey_no),
        ("Measured Plot Area (sq.m)", f"{(xdoc.survey_plan_measured_area_sqm or plot.gross_plot_area_sqm):.2f}"),
        ("Measured Road Width (m)", f"{(xdoc.survey_plan_road_width_m or statutory_road_width_m(plot.road_width_value, plot.road_width_unit)):.1f}"),
        ("Geo-Coordinate Latitude (WGS84)", f"{lat:.6f}"),
        ("Geo-Coordinate Longitude (WGS84)", f"{lng:.6f}"),
        ("Plot Polygon Shape", plot.plot_polygon_shape),
        ("Natural Terrain Slope (%)", f"{plot.natural_terrain_slope_pct:.1f}"),
        ("Rock Formation Present", "Yes" if plot.has_rock_formation_grading else "No"),
        ("Disputed Preliminary FTL", "Yes" if plot.water_body_preliminary_disputed else "No"),
        ("In RCI-DRDL 1500m Zone", "Yes" if plot.in_rci_drdl_1500m_zone else "No"),
        ("In Banjara/Jubilee Ward 8", "Yes" if plot.in_banjara_or_jubilee_hills_ward8 else "No"),
        ("Banjara/Jubilee Subzone", plot.banjara_jubilee_subzone),
        ("In ORRGC 1km Belt", "Yes" if plot.in_orrgc_1km_belt else "No"),
        ("In Erstwhile MCH Core", "Yes" if plot.in_erstwhile_mch_core else "No"),
        ("In Skyscraper Zone", "Yes" if plot.in_skyscraper_zone else "No"),
        ("In CURE Region", ("Yes" if plot.in_cure_region else "No") if plot.in_cure_region is not None else "N/A"),
        ("Geo-Tagged Site Photograph", "Front & abutting road photo enclosed" if "SITE_PHOTOGRAPH" in uploaded else "Not enclosed"),
        ("Property Tax Receipt", "PT Receipt Paid 2026-27 enclosed" if "PROPERTY_TAX_RECEIPT" in uploaded else "Not enclosed"),
        ("Layout Proceeding", "Approved Layout Copy Enclosed" if "APPROVED_LAYOUT_COPY" in uploaded else "UNAPPROVED PLOT — No HMDA/DTCP Layout Proceeding"),
    ], "PHYSICAL SURVEY, GPS COORDINATES & CORRIDOR CHECK")

    _draw_site_diagram_centered(p3[2], req, lat, lng)

    for i, heading in enumerate([
        "MASTER PLAN LAND-USE & ROAD-WIDENING ALIGNMENT EXTRACT",
        "HYDRAA LAKE FTL & STORM-WATER NALA BUFFER OVERLAY",
        "AIRPORT (AAI CCZM) & DEFENCE PERIMETER SCREENING",
        "DGPS BOUNDARY PILLAR COORDINATE SHEET",
        "GEO-TAGGED SITE PHOTOGRAPHS & FIELD INSPECTION LOG",
    ], start=3):
        _write_centered_prose_block(
            p3[i],
            heading,
            [
                f"Satellite parcel verification at {lat:.6f} N, {lng:.6f} E ({plot.locality}) confirms surrounding urban fabric, abutting road right-of-way, and statutory buffer proximity.",
                "All four parcel boundary pillars were surveyed with differential GPS accuracy (< 0.15 m horizontal tolerance) and cross-checked against Master Plan road alignments.",
            ],
        )
    d3.save(folder_dir / "03_Survey_and_Location_Plan.pdf")
    d3.close()

    # =========================================================================
    # 4. Structural, Soil Test, Fire & Sustainability Report PDF (8 Pages)
    # =========================================================================
    d4 = _new_framed_doc(
        "Structural Engineering, Fire Life-Safety & Net-Zero Sustainability Wing",
        "04. GEOTECHNICAL, STRUCTURAL, FIRE & SUSTAINABILITY DOSSIER",
        f"{docket_id}/STRC",
        accent=(0.28, 0.22, 0.36),
    )
    p4 = [d4[i] for i in range(PAGES_PER_DOC)]
    _write_centered_prose_block(
        p4[0],
        "STRUCTURAL & SUSTAINABILITY COMPLIANCE COVER MEMORANDUM",
        [
            f"Prepared under IS 456:2000, IS 1893 (Seismic Zone II), NBC 2016 Part-4, Telangana Cool Roof Policy (G.O.Ms.No. 50/2023), and Rooftop Solar / EV Mobility norms (G.O.Ms.No. 101 & 102) for {plot.project_title}.",
            "Covers soil bearing capacity certification, structural design adequacy, fire tender maneuvering geometry, rainwater harvesting percolation sizing, and electrical load readiness.",
        ],
        signature_block="CERTIFIED STRUCTURAL ENGINEER\nIS 456 / IS 1893 Empanelled\nReg. No: HYD-STR-2026-882",
    )
    _write_centered_kv_table(p4[1], 195, [
        ("Soil Test Report", "Geotechnical SBC = 260 kN/m2 enclosed" if "SOIL_TEST_REPORT" in uploaded else "Not enclosed / exempt"),
        ("Structural Design Certificate", "IS 456 / IS 1893 Seismic Zone II enclosed" if "STRUCTURAL_DESIGN_CERT" in uploaded else "Not enclosed"),
        ("Contractor's All Risks Insurance", "CAR Insurance Policy enclosed" if "CAR_INSURANCE_POLICY" in uploaded else "Not enclosed"),
        ("Builder License", "Registered ULB/HMDA Builder License enclosed" if "BUILDER_LICENSE" in uploaded else "Not applicable"),
        ("Rule 25 Demolition / Mortgage Affidavit", "Notarized Rule 25 Undertakings enclosed" if "SINGLE_WINDOW_UNDERTAKINGS" in uploaded else "Not enclosed"),
        ("Connected Electrical Load (kW)", f"{b.connected_electrical_load_kw:.1f}"),
        ("TS-ECBC Certificate", "Yes" if b.has_ecbc_certificate else "No"),
        ("Estimated Construction Cost (INR)", f"{b.estimated_construction_cost_inr:.0f}"),
        ("Dual Piping System (G.O.49/2023)", "Yes" if b.has_dual_piping_plan else "No"),
        ("Broadband CTI Duct (G.O.49/2023)", "Yes" if b.has_broadband_cti_duct else "No"),
        ("STP & SWM Plan (G.O.135/2017)", "Yes" if b.has_stp_and_swm_plan else "No"),
        ("Solar Water Heating & BG", "Yes" if b.has_solar_water_heating_and_bg else "No"),
        ("Rooftop Solar PV (kWp)", f"{b.rooftop_solar_kwp_provided:.2f}"),
        ("EV Charging Provision", "Yes" if b.has_ev_charging_provision else "No"),
        ("EV Charging Bays (%)", f"{b.ev_charging_bays_pct_provided:.1f}"),
        ("Cool Roof SRI", str(b.cool_roof_sri)),
        ("Cool Roof Spec (G.O.50/2023)", f"SRI={b.cool_roof_sri}, Refl={b.solar_reflectance}, Emit={b.thermal_emittance}" if b.has_cool_roof_spec else "NOT SPECIFIED"),
        ("RWH Pit Volume (m3)", f"{b.rwh_pit_volume_provided_cum:.2f}"),
        ("Dwelling Units", str(b.dwelling_units_count)),
        ("Fire Escape Stair & Lift", "Yes" if b.has_fire_escape_stair_and_lift else "No"),
        ("Fire Command Centre & Fire Tower", "Yes" if b.has_fire_command_centre_and_tower else "No"),
        ("Refuge Areas Provided", "Yes" if b.has_refuge_areas else "No"),
        ("Fire Turning Radius (m)", f"{b.fire_turning_radius_m:.1f}"),
        ("Staircase Width (m)", f"{b.staircase_width_m:.2f}"),
    ], "ENGINEERING, FIRE & NET-ZERO SUSTAINABILITY DECLARATIONS")

    for i, heading in enumerate([
        "GEOTECHNICAL BOREHOLE LOG & SOIL BEARING SUMMARY",
        "IS 1893 SEISMIC & WIND LOAD RESISTANCE DECLARATION",
        "NBC PART-4 FIRE TENDER DRIVEWAY & EGRESS CALCULATIONS",
        "COOL ROOF (SRI), ROOFTOP SOLAR PV & EV LOAD SCHEDULE",
        "RAINWATER HARVESTING PIT & STP/SWM DESIGN SHEET",
        "NOTARIZED STRUCTURAL SAFETY & CAR INSURANCE UNDERTAKING",
    ], start=2):
        _write_centered_prose_block(
            p4[i],
            heading,
            [
                f"Engineering parameters certified for {plot.project_title} ({b.total_habitable_bua_sqm:.0f} sq.m BUA, height {b.total_physical_height_m:.2f} m).",
                "All calculations follow Telangana State Building Rules, Energy Conservation Building Code (ECBC), and NBC 2016 safety standards.",
            ],
        )
    d4.save(folder_dir / "04_Structural_Soil_and_Services.pdf")
    d4.close()

    # =========================================================================
    # 5. Statutory NOCs & TDR Declarations PDF (8 Pages)
    # =========================================================================
    d5 = _new_framed_doc(
        "Inter-Departmental NOC Coordination & Digital TDR Bank Registry",
        "05. STATUTORY NOCs, TDR BANK TOKEN & DECLARATIONS",
        f"{docket_id}/NOCS",
        accent=(0.48, 0.28, 0.08),
    )
    p5 = [d5[i] for i in range(PAGES_PER_DOC)]
    _write_centered_prose_block(
        p5[0],
        "INTER-DEPARTMENTAL CLEARANCES COVER DOSSIER",
        [
            "Consolidated status sheet of mandatory external line-department No Objection Certificates (NOCs), digital Transferable Development Rights (TDR) bank tokens, and notarized single-window affidavits.",
            "Issued for cross-verification against TGFD, Airports Authority of India (NOCAS), Irrigation/HYDRAA, SEIAA, Traffic Police, and NMA registries.",
        ],
    )
    _write_centered_kv_table(p5[1], 245, [
        ("Provisional Fire NOC", "Provisional Fire NOC Granted & Attached" if "PROVISIONAL_FIRE_NOC" in uploaded else "Pending / Not Attached / Exempt"),
        ("AAI Height Clearance NOC", "AAI Height Clearance NOCAS Granted" if "AAI_HEIGHT_NOC" in uploaded else "Within CCZM / Not Attached"),
        ("Irrigation & Revenue FTL NOC", "Irrigation & Revenue FTL NOC Attached" if "IRRIGATION_REVENUE_FTL_NOC" in uploaded else "Pending / Not Attached"),
        ("SEIAA Environmental Clearance", "SEIAA Prior Environmental Clearance Granted" if "SEIAA_ENV_CLEARANCE" in uploaded else "Pending / Not Attached"),
        ("TDR Certificate", f"TDR Bank Token Attached ({b.tdr_submitted_at_permit_sqm:.1f} sq.m)" if ("TDR_CERTIFICATE" in uploaded or b.tdr_submitted_at_permit_sqm > 0) else "Not Submitted"),
        ("Traffic Police NOC", "Traffic Police NOC Granted" if "TRAFFIC_POLICE_NOC" in uploaded else "Not Applicable"),
        ("NMA Monument NOC", "NMA NOC Granted" if "NMA_MONUMENT_NOC" in uploaded else "Not Applicable"),
        ("LTP BuildNow License", "Digitized on ltp.buildnow.telangana.gov.in (Memo 7860/2026)"),
    ], "LINE-DEPARTMENT CLEARANCE STATUS")

    for i, heading in enumerate([
        "TELANGANA FIRE & DISASTER RESPONSE (TGFD) ANNEXURE",
        "AIRPORTS AUTHORITY OF INDIA (NOCAS / CCZM) ANNEXURE",
        "IRRIGATION, REVENUE & HYDRAA FTL CLEARANCE ANNEXURE",
        "SEIAA / TGPCB ENVIRONMENTAL CLEARANCE ANNEXURE",
        "DIGITAL TDR BANK UTILIZATION & ROAD-WIDENING CERTIFICATE",
        "APPLICANT SWORN AFFIDAVIT & INDEMNITY BOND",
    ], start=2):
        _write_centered_prose_block(
            p5[i],
            heading,
            [
                f"Statutory clearance annexure corresponding to file reference {docket_id}/NOCS at {plot.locality} (WGS84: {lat:.6f} N, {lng:.6f} E).",
                "Maintained in full 8-page municipal docket format to preserve official record integrity during Town Planning Officer audit.",
            ],
        )
    d5.save(folder_dir / "05_NOCs_and_Declarations.pdf")
    d5.close()

    (folder_dir / "FORM_INPUT_GUIDE.txt").write_text("\n".join(guide_lines), encoding="utf-8")
    (folder_dir / "expected_input.json").write_text(json.dumps(req.model_dump(), indent=2), encoding="utf-8")


def main():
    OUT_PHASE1.mkdir(parents=True, exist_ok=True)
    for pid, meta in PRESET_DEFINITIONS.items():
        req = meta["request"]
        lat, lng = resolve_site_lat_lng(req.plot.latitude, req.plot.longitude, req.plot.locality, req.plot.revenue_village, req.plot.mandal)
        guide = [
            f"NIRMANSETU PHASE 1 TEST CASE: {meta['short_label']}",
            f"Folder: test_inputs/{meta['folder']}",
            f"Geo-Satellite Coordinates (WGS84): {lat:.6f} N, {lng:.6f} E",
            f"Scenario: {meta['tagline']}",
            f"Expected Verdict: {meta['expected_verdict']}",
            "",
            "PDF FORMAT: 5 Authentic 8-Page Government Submission PDFs (40 pages total per folder).",
            "",
            "HOW TO TEST MANUALLY:",
            "1. Open http://127.0.0.1:5173/ -> Services -> Pre-Submission Building Plan Verification",
            "2. Select and upload ALL 5 PDF files in this folder.",
            "3. Click 'Verify Plan & Generate Compliance Report'.",
        ]
        generate_bundle(OUT_PHASE1 / meta["folder"], req, guide)
        print(f"[Phase 1] Generated: {meta['folder']} (5 x 8-page PDFs, GPS {lat:.4f},{lng:.4f})")

    OUT_PHASE2.mkdir(parents=True, exist_ok=True)
    for cid, meta in PHASE2_TEST_CASES.items():
        req = meta["request"]
        lat, lng = resolve_site_lat_lng(req.plot.latitude, req.plot.longitude, req.plot.locality, req.plot.revenue_village, req.plot.mandal)
        edits_str = ", ".join([f"{t['key']}: {t['from']}{t['unit']} -> {t['to']}{t['unit']}" for t in meta["target_parameters"]])
        guide = [
            f"NIRMANSETU PHASE 2 LIVE GAZETTE WORKFLOW CASE: {meta['short_label']}",
            f"Folder: phase2_test_inputs/{meta['folder']}",
            f"Geo-Satellite Coordinates (WGS84): {lat:.6f} N, {lng:.6f} E",
            f"Before Gazette Amendment Verdict: {meta['baseline_verdict']} (100% PASS)",
            f"After Gazette Amendment Verdict:  {meta['post_amendment_verdict']} (FAIL citing new Gazette G.O.!)",
            f"Target Matrix Amendments in Regulatory Lab: {edits_str}",
            "",
            "PDF FORMAT: 5 Authentic 8-Page Government Submission PDFs (40 pages total per folder).",
        ]
        generate_bundle(OUT_PHASE2 / meta["folder"], req, guide)
        print(f"[Phase 2] Generated: {meta['folder']} (5 x 8-page PDFs, GPS {lat:.4f},{lng:.4f})")

    print("\nDONE! Generated 14 folders x 5 PDFs x 8 pages = 560 realistic government pages with WGS84 GPS pins.")


if __name__ == "__main__":
    main()
