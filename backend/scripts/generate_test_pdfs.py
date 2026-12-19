"""
Generates:
  1. 10 realistic Hyderabad multi-PDF test-case folders under test_inputs/input_01..input_10
  2. 4 dedicated Phase-2 Before-PASS / After-FAIL multi-PDF test-case folders under phase2_test_inputs/p2_case_01..04
"""
import json
from pathlib import Path
import sys
import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from backend.phase2_presets import PHASE2_TEST_CASES
from backend.presets import PRESET_DEFINITIONS
from backend.rules_data import statutory_road_width_m
from backend.schemas import ComplianceEvaluationRequest

OUT_PHASE1 = ROOT / "test_inputs"
OUT_PHASE2 = ROOT / "phase2_test_inputs"


def _doc_header(pg, title: str, subtitle: str, accent=(0.122, 0.227, 0.176)):
    pg.draw_rect(fitz.Rect(0, 0, 595, 58), color=None, fill=accent)
    pg.insert_text((36, 25), title, fontsize=11.5, fontname="hebo", color=(1, 1, 1))
    pg.insert_text((36, 42), subtitle, fontsize=8.0, fontname="helv", color=(0.86, 0.92, 0.88))


def _write_kv_block(pg, y_start: float, rows: list, title: str = "") -> float:
    y = y_start
    if title:
        pg.insert_text((36, y), title, fontsize=9.3, fontname="hebo", color=(0.122, 0.227, 0.176))
        y += 5
        pg.draw_line((36, y), (559, y), color=(0.76, 0.74, 0.68), width=0.7)
        y += 13
    for k, v in rows:
        pg.insert_text((40, y), f"{k}: {v}", fontsize=8.3, fontname="helv", color=(0.12, 0.12, 0.12))
        y += 12.6
        if y > 792:
            break
    return y + 7


def _draw_site_diagram(pg, y_top: float, req: ComplianceEvaluationRequest):
    plot = req.plot
    b = req.building
    box = fitz.Rect(36, y_top, 559, y_top + 215)
    pg.draw_rect(box, color=(0.75, 0.73, 0.67), fill=(0.985, 0.98, 0.955), width=0.8)
    pg.insert_text((46, y_top + 15), "SCHEMATIC SITE PLAN & SETBACK ENVELOPE (CAD PRE-DCR EXTRACT)", fontsize=8.0, fontname="hebo", color=(0.25, 0.25, 0.25))

    pw, pd = max(plot.plot_width_m, 4.0), max(plot.plot_depth_m, 4.0)
    scale = min(300.0 / pw, 124.0 / pd)
    draw_w = pw * scale
    draw_d = pd * scale
    ox = 297.5 - draw_w / 2.0
    oy = y_top + 36

    plot_rect = fitz.Rect(ox, oy, ox + draw_w, oy + draw_d)
    pg.draw_rect(plot_rect, color=(0.12, 0.23, 0.18), fill=(0.91, 0.95, 0.92), width=1.4)

    if plot.abuts_water_body and plot.water_buffer_provided_m > 0:
        bh = min(draw_d * 0.28, max(12.0, plot.water_buffer_provided_m * scale * 0.6))
        pg.draw_rect(fitz.Rect(ox, oy, ox + draw_w, oy + bh), color=(0.12, 0.42, 0.65), fill=(0.82, 0.91, 0.97), width=0.8)
        pg.insert_text((ox + 6, oy + 10), f"WATER BODY BUFFER ({plot.water_buffer_provided_m:.0f}m)", fontsize=6.5, fontname="hebo", color=(0.08, 0.30, 0.50))

    fl = min(draw_w * 0.35, b.side1_setback_m * scale)
    fr = min(draw_w * 0.35, b.side2_setback_m * scale)
    ff = min(draw_d * 0.35, b.front_setback_m * scale)
    fb = min(draw_d * 0.35, b.rear_setback_m * scale)
    bldg_rect = fitz.Rect(ox + fl, oy + fb, ox + draw_w - fr, oy + draw_d - ff)
    pg.draw_rect(bldg_rect, color=(0.16, 0.32, 0.24), fill=(0.78, 0.86, 0.80), width=1.2)
    cx = (bldg_rect.x0 + bldg_rect.x1) / 2.0
    cy = (bldg_rect.y0 + bldg_rect.y1) / 2.0
    pg.insert_text((cx - 28, cy - 2), f"HT: {b.total_physical_height_m:.1f}m", fontsize=7.0, fontname="hebo", color=(0.1, 0.2, 0.14))
    pg.insert_text((cx - 30, cy + 8), f"BUA: {b.total_habitable_bua_sqm:.0f}m2", fontsize=6.5, fontname="helv", color=(0.15, 0.25, 0.19))

    road_rect = fitz.Rect(ox - 30, oy + draw_d + 2, ox + draw_w + 30, oy + draw_d + 27)
    pg.draw_rect(road_rect, color=(0.45, 0.45, 0.45), fill=(0.86, 0.86, 0.84), width=0.8)
    rd_m = statutory_road_width_m(plot.road_width_value, plot.road_width_unit)
    pg.insert_text((ox + draw_w / 2.0 - 58, oy + draw_d + 17), f"ABUTTING ROAD: {plot.road_width_value:.0f} {plot.road_width_unit} ({rd_m:.1f}m)", fontsize=7.2, fontname="hebo", color=(0.2, 0.2, 0.2))


def generate_bundle(folder_dir: Path, req: ComplianceEvaluationRequest, guide_lines: list):
    plot = req.plot
    b = req.building
    xdoc = req.cross_doc
    uploaded = {d.upper() for d in b.uploaded_documents}
    folder_dir.mkdir(parents=True, exist_ok=True)

    # 1. Architectural Building Plan & Area Statement PDF (2 Pages for 100% schedule coverage)
    d1 = fitz.open()
    p1 = d1.new_page(width=595, height=842)
    _doc_header(p1, "01 • ARCHITECTURAL BUILDING PLAN & AREA STATEMENT (SHEET 1/2)", f"{plot.project_title}  |  BuildNow Pre-DCR Drawing")
    y = _write_kv_block(p1, 74, [
        ("Project Title", plot.project_title),
        ("Applicant Name", plot.applicant_name),
        ("Locality", plot.locality),
        ("Revenue Village", plot.revenue_village),
        ("Mandal", plot.mandal),
        ("Survey No.", xdoc.arch_plan_survey_no or plot.survey_no),
        ("Master Plan Zone", plot.master_plan_zone),
        ("Layout Status", plot.layout_status),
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
    ], "A. SITE & APPROACH SCHEDULE")

    y = _write_kv_block(p1, y, [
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
    ], "B. VERTICAL ENVELOPE & FLOOR CONFIGURATION")

    p1b = d1.new_page(width=595, height=842)
    _doc_header(p1b, "01 • ARCHITECTURAL AREA, SETBACK & PARKING SCHEDULE (SHEET 2/2)", f"{plot.project_title}  |  Floor-by-Floor BUA & Setback Matrix")
    yb = _write_kv_block(p1b, 74, [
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
    ], "C. BUA SLABS, SETBACKS, PARKING & TDR")
    _draw_site_diagram(p1b, min(yb + 6, 585), req)
    d1.save(folder_dir / "01_Architectural_Building_Plan.pdf")
    d1.close()

    # 2. Registered Sale Deed & Link Documents PDF
    d2 = fitz.open()
    p2 = d2.new_page(width=595, height=842)
    _doc_header(p2, "02 • REGISTERED SALE DEED & LINK DOCUMENTS", "Registration & Stamps Department (Test Instrument)", (0.38, 0.24, 0.14))
    y2 = _write_kv_block(p2, 82, [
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
    _write_kv_block(p2, y2 + 12, [
        ("Boundary South", f"{(xdoc.sale_deed_road_width_ft or 30.0):.0f} ft wide road"),
        ("Link Documents", "13-year ownership chain link deeds enclosed" if "LINK_DOCUMENTS" in uploaded else "Not enclosed"),
        ("Encumbrance Certificate", "EC No. HYD-2026-99184 — NIL Encumbrance" if "ENCUMBRANCE_CERTIFICATE" in uploaded else "Not enclosed"),
    ], "BOUNDARIES, LINK DEEDS & ENCUMBRANCE CERTIFICATE")
    d2.save(folder_dir / "02_Registered_Sale_Deed.pdf")
    d2.close()

    # 3. Survey, Location Plan & Geo-Tagged Site Photo PDF
    d3 = fitz.open()
    p3 = d3.new_page(width=595, height=842)
    _doc_header(p3, "03 • SURVEY SKETCH, LOCATION PLAN & GEO-TAGGED SITE PHOTO", "Licensed Surveyor Certification & Special Zone Map Check", (0.14, 0.28, 0.42))
    _write_kv_block(p3, 82, [
        ("Survey No.", xdoc.survey_plan_survey_no or plot.survey_no),
        ("Measured Plot Area (sq.m)", f"{(xdoc.survey_plan_measured_area_sqm or plot.gross_plot_area_sqm):.2f}"),
        ("Measured Road Width (m)", f"{(xdoc.survey_plan_road_width_m or statutory_road_width_m(plot.road_width_value, plot.road_width_unit)):.1f}"),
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
    ], "PHYSICAL SURVEY & SPECIAL CORRIDOR VERIFICATION")
    d3.save(folder_dir / "03_Survey_and_Location_Plan.pdf")
    d3.close()

    # 4. Structural, Soil Test, Fire Engineering & Sustainability Services PDF
    d4 = fitz.open()
    p4 = d4.new_page(width=595, height=842)
    _doc_header(p4, "04 • GEOTECHNICAL, STRUCTURAL, FIRE & SUSTAINABILITY REPORT", "IS 456 / NBC 2016 / Cool Roof / AMRUT 2.0 / Solar & EV Dossier", (0.28, 0.22, 0.36))
    _write_kv_block(p4, 82, [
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
    d4.save(folder_dir / "04_Structural_Soil_and_Services.pdf")
    d4.close()

    # 5. Statutory NOCs & TDR Declarations PDF
    d5 = fitz.open()
    p5 = d5.new_page(width=595, height=842)
    _doc_header(p5, "05 • STATUTORY NOCS, TDR BANK TOKEN & DECLARATIONS", "External Line-Department Clearances", (0.48, 0.28, 0.08))
    _write_kv_block(p5, 82, [
        ("Provisional Fire NOC", "Provisional Fire NOC Granted & Attached" if "PROVISIONAL_FIRE_NOC" in uploaded else "Pending / Not Attached / Exempt"),
        ("AAI Height Clearance NOC", "AAI Height Clearance NOCAS Granted" if "AAI_HEIGHT_NOC" in uploaded else "Within CCZM / Not Attached"),
        ("Irrigation & Revenue FTL NOC", "Irrigation & Revenue FTL NOC Attached" if "IRRIGATION_REVENUE_FTL_NOC" in uploaded else "Pending / Not Attached"),
        ("SEIAA Environmental Clearance", "SEIAA Prior Environmental Clearance Granted" if "SEIAA_ENV_CLEARANCE" in uploaded else "Pending / Not Attached"),
        ("TDR Certificate", f"TDR Bank Token Attached ({b.tdr_submitted_at_permit_sqm:.1f} sq.m)" if ("TDR_CERTIFICATE" in uploaded or b.tdr_submitted_at_permit_sqm > 0) else "Not Submitted"),
        ("Traffic Police NOC", "Traffic Police NOC Granted" if "TRAFFIC_POLICE_NOC" in uploaded else "Not Applicable"),
        ("NMA Monument NOC", "NMA NOC Granted" if "NMA_MONUMENT_NOC" in uploaded else "Not Applicable"),
        ("LTP BuildNow License", "Digitized on ltp.buildnow.telangana.gov.in (Memo 7860/2026)"),
    ], "LINE-DEPARTMENT CLEARANCE STATUS")
    d5.save(folder_dir / "05_NOCs_and_Declarations.pdf")
    d5.close()

    (folder_dir / "FORM_INPUT_GUIDE.txt").write_text("\n".join(guide_lines), encoding="utf-8")
    (folder_dir / "expected_input.json").write_text(json.dumps(req.model_dump(), indent=2), encoding="utf-8")


def main():
    OUT_PHASE1.mkdir(parents=True, exist_ok=True)
    for pid, meta in PRESET_DEFINITIONS.items():
        req = meta["request"]
        guide = [
            f"NIRMANSETU PHASE 1 TEST CASE: {meta['short_label']}",
            f"Folder: test_inputs/{meta['folder']}",
            f"Scenario: {meta['tagline']}",
            f"Expected Verdict: {meta['expected_verdict']}",
            "",
            "HOW TO TEST MANUALLY IN CHROME:",
            "1. Open http://127.0.0.1:5173/ -> Click '02 Upload PDFs'",
            "2. Select and upload ALL 5 PDF files in this folder.",
            "3. Click 'Run Deterministic Compliance Audit'.",
        ]
        generate_bundle(OUT_PHASE1 / meta["folder"], req, guide)
        print(f"[Phase 1] Generated: {meta['folder']} (5 PDFs)")

    OUT_PHASE2.mkdir(parents=True, exist_ok=True)
    for cid, meta in PHASE2_TEST_CASES.items():
        req = meta["request"]
        edits_str = ", ".join([f"{t['key']}: {t['from']}{t['unit']} -> {t['to']}{t['unit']}" for t in meta["target_parameters"]])
        guide = [
            f"NIRMANSETU PHASE 2 LIVE GAZETTE WORKFLOW CASE: {meta['short_label']}",
            f"Folder: phase2_test_inputs/{meta['folder']}",
            f"Before Gazette Amendment Verdict: {meta['baseline_verdict']} (100% PASS)",
            f"After Gazette Amendment Verdict:  {meta['post_amendment_verdict']} (FAIL citing new Gazette G.O.!)",
            f"Target Matrix Amendments in Regulatory Lab: {edits_str}",
            "",
            "WHY IT FLIPS:",
            meta["why_it_flips"],
            "",
            "STEP-BY-STEP DEMO FLOW:",
            "1. Open Regulatory Lab (http://127.0.0.1:5174/) -> Click '1. Connect & Scrape Telangana e-Gazette'.",
            "2. Open Official NirmanSetu Portal (http://127.0.0.1:5173/) -> '02 Upload PDFs' -> Upload all 5 PDFs from this folder.",
            "   -> Result: READY FOR SUBMISSION (100% PASS)!",
            f"3. Go back to Regulatory Lab (http://127.0.0.1:5174/) -> Edit ({edits_str}) or click 'Stage Recommended Matrix Edits'",
            "   -> Click '2. Publish Official G.O. & Sync Gazette'.",
            "4. Optional: Open Telangana e-Gazette Government Website (http://127.0.0.1:8001/gazette) and inspect the newly published official signed G.O. PDF!",
            "5. Return to NirmanSetu (http://127.0.0.1:5173/) -> Upload/Run the EXACT SAME 5 PDFs again.",
            "   -> Result: REJECTED PRE SCRUTINY — explicitly marked 'RECENTLY UPDATED VIA e-GAZETTE' with link to the new G.O. PDF!",
            "6. Click '3. Stop Lab & Reset All Rules' in Regulatory Lab to restore baseline.",
        ]
        generate_bundle(OUT_PHASE2 / meta["folder"], req, guide)
        print(f"[Phase 2] Generated: {meta['folder']} (5 PDFs + PHASE2 GUIDE)")

    print(f"\nDONE! Generated 10 Phase-1 folders + 4 Phase-2 folders (70 PDFs total).")


if __name__ == "__main__":
    main()
