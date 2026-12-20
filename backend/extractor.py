import base64
import re
from typing import Any, Dict, List, Tuple
import fitz  # PyMuPDF

from .gemini_client import call_gemini_json
from .schemas import ProvenanceField


def _safe_float(val: Any) -> float | None:
    if val is None:
        return None
    if isinstance(val, (int, float)):
        return float(val)
    s = str(val).strip()
    if s.upper() in ("N/A", "NONE", "NULL", "-"):
        return None
    m = re.search(r"-?\d[\d,]*(?:\.\d+)?", s)
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except Exception:
        return None


def _parse_bool(val: Any) -> bool | None:
    if val is None:
        return None
    if isinstance(val, bool):
        return val
    s = str(val).strip().lower()
    if s in ("yes", "true", "y", "1", "provided", "compliant", "present", "enclosed", "granted"):
        return True
    if s in ("no", "false", "n", "0", "not provided", "not specified", "missing", "not enclosed", "none"):
        return False
    if s.startswith("provided") or s.startswith("yes") or "enclosed" in s or "sri=" in s:
        return True
    if s.startswith("not ") or "missing" in s:
        return False
    return None


def _extract_kv_pairs(full_text: str) -> Dict[str, str]:
    """Extracts structured 'Key: Value' pairs from PDF digital text."""
    pairs: Dict[str, str] = {}
    for line in full_text.splitlines():
        line_s = line.strip()
        if not line_s or len(line_s) > 240:
            continue
        if ":" in line_s:
            k, v = line_s.split(":", 1)
            k_c = re.sub(r"\s+", " ", k.strip()).lower()
            v_c = v.strip()
            if 2 <= len(k_c) <= 75 and v_c:
                pairs[k_c] = v_c
    return pairs


def _regex_search(patterns: List[str], text: str) -> str | None:
    for pat in patterns:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            return m.group(1).strip()
    return None


def _line_is_positive(line_low: str) -> bool:
    negatives = ("not attached", "not obtained", "pending", "not enclosed", "not submitted", "not applicable", "unapproved plot")
    return not any(neg in line_low for neg in negatives)


def _classify_doc_tags(filename: str, full_text: str) -> List[str]:
    """Classifies uploaded statutory document & NOC tags strictly line-by-line so negative lines never suppress positive ones."""
    tags: List[str] = []
    fn_low = filename.lower()
    text_low = full_text.lower()

    if "sale_deed" in fn_low or "registered sale deed" in text_low or "title deed" in text_low or "draft sale deed" in text_low or "sale deed" in text_low:
        tags.append("REGISTERED_SALE_DEED")
    if "architect" in fn_low or "building_plan" in fn_low or "architectural building plan" in text_low or "building permit order" in text_low or "approved layout" in fn_low:
        tags.append("ARCHITECTURAL_PLAN_PDF")
    if ("fire services" in text_low or "fire service department" in text_low) and ("provisional no objection certificate" in text_low or "no objection certificate" in text_low):
        tags.append("PROVISIONAL_FIRE_NOC")

    for raw_line in full_text.splitlines():
        ll = raw_line.strip().lower()
        if not ll:
            continue
        pos = _line_is_positive(ll)
        if ("link document" in ll or "ownership chain" in ll or "link deed" in ll) and pos:
            tags.append("LINK_DOCUMENTS")
        if ("encumbrance certificate" in ll or "ec no." in ll) and pos:
            tags.append("ENCUMBRANCE_CERTIFICATE")
        if ("site photograph" in ll or "geo-tagged" in ll) and pos:
            tags.append("SITE_PHOTOGRAPH")
        if ("property tax" in ll or "pt receipt" in ll or "vlt receipt" in ll) and pos:
            tags.append("PROPERTY_TAX_RECEIPT")
        if ("approved layout" in ll or "layout proceeding" in ll) and pos and "exempt" not in ll:
            tags.append("APPROVED_LAYOUT_COPY")
        if ("lrs proceeding" in ll or "lrs regularized" in ll or "lrs regularised" in ll) and pos:
            tags.append("LRS_PROCEEDING")
        if ("demolition / mortgage affidavit" in ll or "demolition affidavit" in ll or "notarized rule 25" in ll) and pos:
            tags.append("SINGLE_WINDOW_UNDERTAKINGS")
        if ("soil test" in ll or "geotechnical" in ll) and pos and "exempt" not in ll:
            tags.append("SOIL_TEST_REPORT")
        if ("structural design" in ll or "is 456" in ll) and pos:
            tags.append("STRUCTURAL_DESIGN_CERT")
        if ("contractor's all risks" in ll or "contractor’s all risk" in ll or "contractor's all risk" in ll or "car insurance" in ll) and pos:
            tags.append("CAR_INSURANCE_POLICY")
        if ("builder license" in ll or "developer registration" in ll) and pos:
            tags.append("BUILDER_LICENSE")
        if ("provisional fire noc" in ll or "fire safety noc" in ll) and pos and "exempt" not in ll:
            tags.append("PROVISIONAL_FIRE_NOC")
        if ("aai height clearance" in ll or "nocas granted" in ll) and pos and "within cczm" not in ll:
            tags.append("AAI_HEIGHT_NOC")
        if ("ftl noc" in ll or "irrigation & revenue ftl noc" in ll) and pos:
            tags.append("IRRIGATION_REVENUE_FTL_NOC")
        if ("seiaa" in ll or "environmental clearance" in ll) and pos:
            tags.append("SEIAA_ENV_CLEARANCE")
        if ("tdr certificate" in ll or "tdr bank token" in ll) and pos:
            tags.append("TDR_CERTIFICATE")
        if "traffic police noc" in ll and pos:
            tags.append("TRAFFIC_POLICE_NOC")
        if ("registered jda" in ll or "joint development agreement" in ll) and pos:
            tags.append("REGISTERED_JDA")
        if ("nma monument noc" in ll or "nma noc granted" in ll) and pos:
            tags.append("NMA_MONUMENT_NOC")

    return sorted(set(tags))


def extract_documents_hybrid(
    files: List[Tuple[str, bytes]], use_gemini: bool = True
) -> Dict[str, Any]:
    """
    3-Layer Hybrid Document Extractor:
      Layer 1: PyMuPDF (fitz) fast digital text & key-value extraction with file/page provenance.
      Layer 2: Gemini Multimodal (for scanned/low-text PDFs or low-field unstructured submissions).
      Layer 3: Returns editable payload + per-field provenance + confidence score for human verification.
    """
    doc_summaries = []
    combined_pages: List[Tuple[str, int, str]] = []
    scanned_images: List[Dict[str, str]] = []
    detected_docs = set()
    low_conf = 0.96

    sale_deed_text = ""
    survey_text = ""
    arch_text = ""
    services_text = ""

    for filename, data in files:
        fn_low = filename.lower()
        page_count = 0
        total_chars = 0
        file_text_parts = []
        try:
            pdf = fitz.open(stream=data, filetype="pdf")
            page_count = len(pdf)
            for p_idx in range(page_count):
                page = pdf[p_idx]
                txt = page.get_text("text") or ""
                total_chars += len(txt.strip())
                file_text_parts.append(txt)
                combined_pages.append((filename, p_idx + 1, txt))
                if len(txt.strip()) < 80 and p_idx < 2 and len(scanned_images) < 3:
                    pix = page.get_pixmap(dpi=130)
                    b64 = base64.b64encode(pix.tobytes("png")).decode("ascii")
                    scanned_images.append({"mime_type": "image/png", "data": b64})
                    low_conf = min(low_conf, 0.78)
            pdf.close()
        except Exception as e:
            doc_summaries.append({
                "filename": filename,
                "pages": 0,
                "chars": 0,
                "mode": "ERROR",
                "error": str(e),
                "detected_tags": [],
            })
            continue

        file_full = "\n".join(file_text_parts)
        f_low = file_full.lower()
        tags = _classify_doc_tags(filename, file_full)
        detected_docs.update(tags)

        if "sale_deed" in fn_low or "registered sale deed" in f_low:
            sale_deed_text += "\n" + file_full
        elif "survey" in fn_low or "location_plan" in fn_low or "physical survey verification" in f_low:
            survey_text += "\n" + file_full
        elif "architect" in fn_low or "building_plan" in fn_low or "setback schedule" in f_low:
            arch_text += "\n" + file_full
        else:
            services_text += "\n" + file_full

        mode = "DIGITAL_PYMUPDF" if total_chars >= 100 else "GEMINI_VISION_OCR"
        doc_summaries.append({
            "filename": filename,
            "pages": page_count,
            "chars": total_chars,
            "mode": mode,
            "detected_tags": tags,
        })

    all_text = "\n\n".join([f"--- FILE: {fn} (Page {pg}) ---\n{tx}" for fn, pg, tx in combined_pages])
    provenance: List[ProvenanceField] = []

    def record_prov(field: str, value: Any, source_kw: str, unit: str | None = None, conf: float = 0.97):
        src_file = files[0][0] if files else "Uploaded PDF"
        src_pg = 1
        snippet = ""
        for fn, pg, tx in combined_pages:
            if source_kw.lower() in tx.lower():
                src_file = fn
                src_pg = pg
                for ln in tx.splitlines():
                    if source_kw.lower() in ln.lower():
                        snippet = ln.strip()[:140]
                        break
                break
        provenance.append(
            ProvenanceField(
                field_name=field,
                value=value,
                unit=unit,
                source_document=src_file,
                page_number=src_pg,
                confidence=conf,
                snippet=snippet,
            )
        )

    plot_data: Dict[str, Any] = {}
    bldg_data: Dict[str, Any] = {}
    xdoc_data: Dict[str, Any] = {
        "lowest_ocr_confidence": low_conf,
        "architect_confirmed_low_ocr": low_conf >= 0.85,
    }

    # 1. Sale Deed extraction
    if sale_deed_text:
        sd_owner = _regex_search([r"Purchaser\s*/\s*Owner\s*:\s*(.+)", r"Owner Name\s*:\s*(.+)", r"Vendee\s*:\s*(.+)"], sale_deed_text)
        sd_sy = _regex_search([r"Survey No\.?\s*:\s*([^\n|]+)"], sale_deed_text)
        sd_area = _safe_float(_regex_search([r"Plot Area \(sq\.m\)\s*:\s*([\d.,]+)", r"Schedule Extent\s*:\s*([\d.,]+)\s*sq\.?m"], sale_deed_text))
        sd_rd_ft = _safe_float(_regex_search([r"Abutting Road Width \(ft\)\s*:\s*([\d.,]+)", r"(\d+)\s*ft\s*wide\s*road"], sale_deed_text))
        sd_rd_m = _safe_float(_regex_search([r"Abutting Road Width \(m\)\s*:\s*([\d.,]+)"], sale_deed_text))
        sd_date = _regex_search([r"Registration Date\s*:\s*(\d{4}-\d{2}-\d{2})"], sale_deed_text)
        sd_dist = _regex_search([r"District\s*:\s*(.+)"], sale_deed_text)
        sd_plotno = _regex_search([r"Plot No\.?\s*:\s*(.+)"], sale_deed_text)
        if sd_owner:
            xdoc_data["sale_deed_owner_name"] = sd_owner
            plot_data["owner_name"] = sd_owner
            record_prov("sale_deed_owner_name", sd_owner, "Purchaser / Owner", conf=0.98)
        if sd_sy:
            xdoc_data["sale_deed_survey_no"] = sd_sy
            plot_data["survey_no"] = sd_sy
            record_prov("sale_deed_survey_no", sd_sy, "Survey No", conf=0.98)
        if sd_area is not None:
            xdoc_data["sale_deed_plot_area_sqm"] = sd_area
            record_prov("sale_deed_plot_area_sqm", sd_area, "Plot Area (sq.m)", unit="sq.m", conf=0.99)
        if sd_rd_ft is not None:
            xdoc_data["sale_deed_road_width_ft"] = sd_rd_ft
            record_prov("sale_deed_road_width_ft", sd_rd_ft, "Abutting Road Width (ft)", unit="ft", conf=0.98)
        if sd_rd_m is not None:
            xdoc_data["sale_deed_road_width_m"] = sd_rd_m
        if sd_date:
            xdoc_data["sale_deed_registration_date"] = sd_date
            plot_data["registered_sale_deed_date"] = sd_date
            record_prov("sale_deed_registration_date", sd_date, "Registration Date", conf=0.99)
        if sd_dist:
            plot_data["district"] = sd_dist
        if sd_plotno:
            plot_data["plot_no"] = sd_plotno

    # 2. Survey Plan extraction
    if survey_text:
        sv_sy = _regex_search([r"Survey No\.?\s*:\s*([^\n|]+)"], survey_text)
        sv_area = _safe_float(_regex_search([r"Measured Plot Area \(sq\.m\)\s*:\s*([\d.,]+)", r"Surveyed Extent\s*:\s*([\d.,]+)"], survey_text))
        sv_rd_m = _safe_float(_regex_search([r"Measured Road Width \(m\)\s*:\s*([\d.,]+)", r"Physical Road Width\s*:\s*([\d.,]+)"], survey_text))
        if sv_sy:
            xdoc_data["survey_plan_survey_no"] = sv_sy
        if sv_area is not None:
            xdoc_data["survey_plan_measured_area_sqm"] = sv_area
            record_prov("survey_plan_measured_area_sqm", sv_area, "Measured Plot Area", unit="sq.m", conf=0.98)
        if sv_rd_m is not None:
            xdoc_data["survey_plan_road_width_m"] = sv_rd_m

    # 3. Comprehensive Key-Value Extraction across Architectural, Survey & Services PDFs
    kv_all = _extract_kv_pairs(all_text)

    def pick_str(keys: List[str]) -> str | None:
        for k in keys:
            if k in kv_all:
                return kv_all[k]
        return None

    def pick_num(keys: List[str]) -> float | None:
        s = pick_str(keys)
        return _safe_float(s) if s is not None else None

    def pick_bool(keys: List[str]) -> bool | None:
        s = pick_str(keys)
        return _parse_bool(s) if s is not None else None

    # Plot Strings & Numbers
    for k_dst, k_list, kind in [
        ("project_title", ["project title", "project name"], "str"),
        ("applicant_name", ["applicant name", "applicant"], "str"),
        ("mandal", ["mandal"], "str"),
        ("revenue_village", ["revenue village", "village"], "str"),
        ("locality", ["locality", "area / locality"], "str"),
        ("survey_no", ["survey no.", "survey no", "sy. no."], "str"),
        ("layout_status", ["layout status", "layout classification"], "str"),
        ("master_plan_zone", ["master plan zone", "zoning"], "str"),
        ("gross_plot_area_sqm", ["gross plot area (sq.m)", "gross plot area"], "num"),
        ("net_plot_area_sqm", ["net plot area (sq.m)", "net plot area"], "num"),
        ("road_widening_surrender_sqm", ["road widening surrender (sq.m)", "road widening area (sq.m)"], "num"),
        ("plot_width_m", ["plot width (m)"], "num"),
        ("plot_depth_m", ["plot depth (m)"], "num"),
        ("latitude", ["geo-coordinate latitude (wgs84)", "site latitude (wgs84)", "latitude (wgs84)", "latitude"], "num"),
        ("longitude", ["geo-coordinate longitude (wgs84)", "site longitude (wgs84)", "longitude (wgs84)", "longitude"], "num"),
        ("road_width_value", ["declared road width value", "approach road width"], "num"),
        ("road_width_unit", ["declared road width unit", "road width unit"], "str"),
        ("water_body_type", ["water body type"], "str"),
        ("water_buffer_provided_m", ["water buffer provided (m)"], "num"),
        ("distance_from_water_body_ftl_to_building_m", ["ftl to building wall distance (m)"], "num"),
        ("sro_basic_value_inr_per_sqyd", ["sro basic value (inr/sq.yd)"], "num"),
        ("banjara_jubilee_subzone", ["banjara/jubilee subzone"], "str"),
        ("natural_terrain_slope_pct", ["natural terrain slope (%)"], "num"),
        ("plot_polygon_shape", ["plot polygon shape"], "str"),
        ("has_rock_formation_grading", ["rock formation present"], "bool"),
        ("in_rci_drdl_1500m_zone", ["in rci-drdl 1500m zone"], "bool"),
        ("in_banjara_or_jubilee_hills_ward8", ["in banjara/jubilee ward 8"], "bool"),
        ("in_orrgc_1km_belt", ["in orrgc 1km belt"], "bool"),
        ("in_erstwhile_mch_core", ["in erstwhile mch core"], "bool"),
        ("in_skyscraper_zone", ["in skyscraper zone"], "bool"),
        ("in_cure_region", ["in cure region"], "bool"),
        ("provides_7m_service_road", ["7m service road provided"], "bool"),
        ("water_body_preliminary_disputed", ["disputed preliminary ftl"], "bool"),
    ]:
        v = pick_num(k_list) if kind == "num" else (pick_bool(k_list) if kind == "bool" else pick_str(k_list))
        if v is not None:
            plot_data[k_dst] = v
            if kind != "bool":
                record_prov(k_dst, v, k_list[0], conf=0.97)

    if plot_data.get("water_body_type") and plot_data["water_body_type"] != "NONE":
        plot_data["abuts_water_body"] = True
    if "disputed preliminary ftl: true" in all_text.lower():
        plot_data["water_body_preliminary_disputed"] = True

    # Building Strings, Numbers & Booleans
    for k_dst, k_list, kind in [
        ("occupancy_category", ["occupancy category", "occupancy"], "str"),
        ("novel_use_description", ["novel use description"], "str"),
        ("above_ground_habitable_floors", ["above-ground habitable floors", "habitable floors"], "int"),
        ("total_above_ground_floors_incl_podium", ["total above-ground floors incl. podium"], "int"),
        ("num_cellars", ["number of cellars", "cellars / basements"], "int"),
        ("has_stilt_floor", ["has stilt floor"], "bool"),
        ("stilt_height_m", ["stilt height (m)"], "num"),
        ("has_podium_parking", ["has podium parking"], "bool"),
        ("podium_floors_count", ["podium floors"], "int"),
        ("podium_height_m", ["podium height (m)"], "num"),
        ("podium_setback_all_round_m", ["podium setback (m)"], "num"),
        ("tower_stepback_from_podium_edge_m", ["tower step-back (m)"], "num"),
        ("height_excl_stilt_or_podium_m", ["height excl. stilt/podium (m)", "effective height (m)"], "num"),
        ("total_physical_height_m", ["total physical height (m)", "total building height (m)"], "num"),
        ("building_length_m", ["building length (m)"], "num"),
        ("plinth_ground_coverage_sqm", ["plinth ground coverage (sq.m)", "ground coverage (sq.m)"], "num"),
        ("total_habitable_bua_sqm", ["total habitable bua (sq.m)", "total built-up area (sq.m)"], "num"),
        ("commercial_component_bua_sqm", ["commercial component bua (sq.m)"], "num"),
        ("residential_component_bua_sqm", ["residential component bua (sq.m)"], "num"),
        ("bua_up_to_15m_sqm", ["bua up to 15m (sq.m)"], "num"),
        ("bua_gt_15m_to_17_floors_sqm", ["bua >15m to 17 floors (sq.m)"], "num"),
        ("bua_above_17_floors_sqm", ["bua above 17 floors (sq.m)"], "num"),
        ("bua_floors_11_to_20_sqm", ["bua floors 11 to 20 (sq.m)"], "num"),
        ("bua_above_20_floors_sqm", ["bua above 20 floors (sq.m)"], "num"),
        ("front_setback_m", ["front setback (m)"], "num"),
        ("rear_setback_m", ["rear setback (m)"], "num"),
        ("side1_setback_m", ["side-1 setback (m)", "left setback (m)"], "num"),
        ("side2_setback_m", ["side-2 setback (m)", "right setback (m)"], "num"),
        ("tot_lot_area_sqm", ["tot-lot area (sq.m)"], "num"),
        ("tot_lot_min_width_m", ["tot-lot min width (m)"], "num"),
        ("provided_parking_area_sqm", ["provided parking area (sq.m)", "total parking area (sq.m)"], "num"),
        ("visitors_parking_area_sqm", ["visitors parking (sq.m)"], "num"),
        ("cellar_setback_from_boundary_m", ["cellar setback (m)"], "num"),
        ("uses_tdr", ["uses tdr"], "bool"),
        ("tdr_submitted_at_permit_sqm", ["tdr submitted at permit (sq.m)"], "num"),
        ("rwh_pit_volume_provided_cum", ["rwh pit volume (m3)"], "num"),
        ("rooftop_area_sqm", ["rooftop area (sq.m)"], "num"),
        ("cool_roof_sri", ["cool roof sri"], "int"),
        ("dwelling_units_count", ["dwelling units"], "int"),
        ("connected_electrical_load_kw", ["connected electrical load (kw)"], "num"),
        ("estimated_construction_cost_inr", ["estimated construction cost (inr)"], "num"),
        ("has_dual_piping_plan", ["dual piping system (g.o.49/2023)"], "bool"),
        ("has_broadband_cti_duct", ["broadband cti duct (g.o.49/2023)"], "bool"),
        ("has_stp_and_swm_plan", ["stp & swm plan (g.o.135/2017)"], "bool"),
        ("has_solar_water_heating_and_bg", ["solar water heating & bg"], "bool"),
        ("has_ecbc_certificate", ["ts-ecbc certificate"], "bool"),
        ("has_ev_charging_provision", ["ev charging provision"], "bool"),
        ("ev_charging_bays_pct_provided", ["ev charging bays (%)"], "num"),
        ("rooftop_solar_kwp_provided", ["rooftop solar pv (kwp)"], "num"),
        ("has_fire_escape_stair_and_lift", ["fire escape stair & lift"], "bool"),
        ("has_fire_command_centre_and_tower", ["fire command centre & fire tower"], "bool"),
        ("has_refuge_areas", ["refuge areas provided"], "bool"),
        ("fire_turning_radius_m", ["fire turning radius (m)"], "num"),
        ("staircase_width_m", ["staircase width (m)"], "num"),
        ("has_shared_continuous_basement_across_owners", ["shared continuous basement across owners"], "bool"),
    ]:
        if kind in ("num", "int"):
            v = pick_num(k_list)
            if v is not None and kind == "int":
                v = int(round(float(v)))
        elif kind == "bool":
            v = pick_bool(k_list)
        else:
            v = pick_str(k_list)
        if v is not None:
            bldg_data[k_dst] = v
            if kind != "bool":
                record_prov(k_dst, v, k_list[0], conf=0.97)

    # Parse composite Cool Roof line e.g. "SRI=94, Refl=0.74, Emit=0.82" or "NOT SPECIFIED"
    cr_raw = pick_str(["cool roof spec (g.o.50/2023)"])
    if cr_raw:
        if "not specified" in cr_raw.lower():
            bldg_data["has_cool_roof_spec"] = False
        else:
            bldg_data["has_cool_roof_spec"] = True
            m_refl = re.search(r"Refl\s*=\s*([\d.]+)", cr_raw, re.I)
            m_emit = re.search(r"Emit\s*=\s*([\d.]+)", cr_raw, re.I)
            if m_refl:
                bldg_data["solar_reflectance"] = float(m_refl.group(1))
            if m_emit:
                bldg_data["thermal_emittance"] = float(m_emit.group(1))

    if bldg_data.get("podium_floors_count", 0) > 0:
        bldg_data["has_podium_parking"] = True

    if "gross_plot_area_sqm" in plot_data and "arch_plan_gross_plot_area_sqm" not in xdoc_data:
        xdoc_data["arch_plan_gross_plot_area_sqm"] = plot_data["gross_plot_area_sqm"]
    if arch_text:
        arch_sy = _regex_search(
            [r"Survey No\.?[ \t]*:[ \t]*([^\r\n|]+?)(?=\.\s+Geo[- ]Tagged Satellite Coordinates\b|[\r\n|]|$)"],
            arch_text,
        )
        if arch_sy:
            xdoc_data["arch_plan_survey_no"] = arch_sy

    # Layer 2: Gemini Multimodal fallback for scanned/unstructured third-party PDFs (e.g. real GHMC/HMDA/TS-bPASS/TG-bPASS/Fire NOC PDFs)
    used_gemini = False
    if use_gemini and (scanned_images or len(plot_data) + len(bldg_data) < 6):
        schema_prompt = f"""
You are NirmanSetu's Layer-2 Telangana Building Plan Document Extractor.
Extract verified numeric and categorical fields from the attached REAL Hyderabad/Telangana building permit, layout plan, sale deed, or Fire/AAI NOC documents.
Return STRICTLY a JSON object with keys: "plot" (dict), "building" (dict), "cross_doc" (dict).
Use ONLY these exact canonical field names (omit any field not explicitly present in the document — NEVER invent numbers):

"plot" allowed keys:
- "project_title" (string)
- "applicant_name" (string)
- "owner_name" (string)
- "district" (string, e.g. "Hyderabad", "Rangareddy", "Medchal-Malkajgiri", "Sangareddy")
- "mandal" (string, e.g. "Serilingampally", "Patancheru", "Gandipet", "DundigalGandimaisamma")
- "revenue_village" (string)
- "locality" (string)
- "survey_no" (string)
- "plot_no" (string)
- "gross_plot_area_sqm" (float, in sq.m — e.g. Site Area / Extent in Sq.Mt)
- "road_widening_surrender_sqm" (float, in sq.m — e.g. Road affected area)
- "net_plot_area_sqm" (float, in sq.m)
- "road_width_value" (float)
- "road_width_unit" ("M" or "FT")
- "abuts_water_body" (bool — true if Nala affected area > 0 or lake/water body abutting)

"building" allowed keys:
- "occupancy_category" (one of: "INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT", "GROUP_HOUSING", "COMMERCIAL_OFFICE", "RETAIL_SHOPPING_MALL", "HOTEL_HOSPITALITY", "HOSPITAL_NURSING_HOME", "SCHOOL_EDUCATIONAL", "IT_ITES_COMPLEX", "MIXED_USE")
- "num_cellars" (int — number of cellars/basements)
- "has_stilt_floor" (bool)
- "above_ground_habitable_floors" (int — number of habitable upper/ground floors, e.g. "1 Stilt + 5 upper floors" -> 5; "1 Ground + 41 upper floors" -> 42; "1 Stilt + 23 upper floors" -> 23)
- "total_physical_height_m" (float, in meters — max building height)
- "height_excl_stilt_or_podium_m" (float, in meters — height excluding stilt/podium; if only total height is given and stilt exists, subtract 3.0m)
- "total_habitable_bua_sqm" (float, in sq.m — total built-up area)
- "front_setback_m" (float, in meters)
- "rear_setback_m" (float, in meters)
- "side1_setback_m" (float, in meters)
- "side2_setback_m" (float, in meters)
- "tot_lot_area_sqm" (float, in sq.m)
- "provided_parking_area_sqm" (float, in sq.m)
- "dwelling_units_count" (int)

"cross_doc" allowed keys:
- "sale_deed_owner_name" (string)
- "sale_deed_survey_no" (string)
- "sale_deed_locality" (string)
- "sale_deed_plot_area_sqm" (float)
- "arch_plan_gross_plot_area_sqm" (float)
- "arch_plan_net_plot_area_sqm" (float)

DOCUMENT TEXT:
{all_text[:22000]}
"""
        ai_res = call_gemini_json(
            prompt=schema_prompt,
            inline_images=scanned_images if scanned_images else None,
            timeout=25.0,
        )
        if isinstance(ai_res, dict):
            from .schemas import BuildingProposalInput, CrossDocValues, PlotAndSiteInput

            valid_plot_keys = set(PlotAndSiteInput.model_fields.keys())
            valid_bldg_keys = set(BuildingProposalInput.model_fields.keys())
            valid_xdoc_keys = set(CrossDocValues.model_fields.keys())

            used_gemini = True
            for k, v in (ai_res.get("plot") or {}).items():
                if k in valid_plot_keys and k not in plot_data and v is not None:
                    plot_data[k] = v
                    provenance.append(ProvenanceField(field_name=k, value=v, source_document="Gemini Multimodal Layer-2", page_number=1, confidence=0.88))
            for k, v in (ai_res.get("building") or {}).items():
                if k in valid_bldg_keys and k not in bldg_data and v is not None:
                    bldg_data[k] = v
                    provenance.append(ProvenanceField(field_name=k, value=v, source_document="Gemini Multimodal Layer-2", page_number=1, confidence=0.88))
            for k, v in (ai_res.get("cross_doc") or {}).items():
                if k in valid_xdoc_keys and k not in xdoc_data and v is not None:
                    xdoc_data[k] = v

            # Synchronize height fields if only one of total / excl-stilt height was extracted
            if "total_physical_height_m" in bldg_data and "height_excl_stilt_or_podium_m" not in bldg_data:
                stilt_ded = 3.0 if bldg_data.get("has_stilt_floor") else 0.0
                bldg_data["height_excl_stilt_or_podium_m"] = round(max(3.0, float(bldg_data["total_physical_height_m"]) - stilt_ded), 2)
            elif "height_excl_stilt_or_podium_m" in bldg_data and "total_physical_height_m" not in bldg_data:
                stilt_add = 3.0 if bldg_data.get("has_stilt_floor") else 0.0
                bldg_data["total_physical_height_m"] = round(float(bldg_data["height_excl_stilt_or_podium_m"]) + stilt_add, 2)

    if detected_docs:
        bldg_data["uploaded_documents"] = sorted(detected_docs)

    return {
        "documents": doc_summaries,
        "detected_uploaded_docs": sorted(detected_docs),
        "extracted_plot": plot_data,
        "extracted_building": bldg_data,
        "extracted_cross_doc": xdoc_data,
        "provenance": [p.model_dump() for p in provenance[:45]],
        "used_gemini_layer2": used_gemini,
        "needs_human_confirmation": True,
    }
