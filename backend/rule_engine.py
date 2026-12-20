from datetime import datetime
import uuid
from typing import Dict, List, Optional, Tuple

from .gazette_scraper import load_gazette_state
from .geo_coordinates import compute_site_polygons_latlng, resolve_site_lat_lng
from .rules_data import (
    FCDA_56_VILLAGES,
    GO_111_CATCHMENT_VILLAGES,
    HAKIMPET_FUNNEL_VILLAGES,
    OFFICIAL_GO_URLS,
    RCI_DRDL_12_VILLAGES,
    RULES_CATALOG,
    resolve_cure_corporation,
    statutory_road_width_m,
)
from .schemas import (
    AmendmentStep,
    BuildingProposalInput,
    ComplianceEvaluationRequest,
    ComplianceReport,
    CrossDocAuditItem,
    CrossDocValues,
    DocumentChecklistItem,
    FeeAndMortgageSummary,
    FeeLineItem,
    JurisdictionSummary,
    OfficerEscalationItem,
    PlotAndSiteInput,
    RuleFinding,
    VisualMapGeometry,
)


def _road_col_idx(road_m: float) -> int:
    if road_m <= 12.0:
        return 0
    if road_m <= 18.0:
        return 1
    if road_m <= 24.0:
        return 2
    if road_m <= 30.0:
        return 3
    return 4


def _lookup_table_iii_building_line(net_plot_sqm: float, road_m: float, is_commercial_or_ind: bool) -> float:
    table_key = "table_iii_c_commercial_2024" if is_commercial_or_ind else "table_iii_residential_institutional"
    rows = RULES_CATALOG[table_key]["rows"]
    col = _road_col_idx(road_m)
    matched = []
    for idx, r in enumerate(rows):
        pmin, pmax = r["plot_min"], r["plot_max"]
        if not is_commercial_or_ind and idx == 0:
            ok = net_plot_sqm < 50.0
        elif not is_commercial_or_ind and idx in (1, 2):
            ok = 50.0 <= net_plot_sqm <= 100.0
        elif is_commercial_or_ind and idx in (0, 1):
            ok = net_plot_sqm <= 300.0
        else:
            ok = pmin < net_plot_sqm <= pmax
        if ok:
            matched.append(r["front"][col])
    return max(matched) if matched else 3.0


def _lookup_non_high_rise_row(
    net_plot_sqm: float, height_excl_stilt_m: float, is_commercial_or_ind: bool
) -> Tuple[Optional[dict], float]:
    """Returns (matching_row_or_None, max_height_for_plot_bracket)."""
    table_key = "table_iii_c_commercial_2024" if is_commercial_or_ind else "table_iii_residential_institutional"
    rows = RULES_CATALOG[table_key]["rows"]
    bracket_rows = []
    for idx, r in enumerate(rows):
        pmin, pmax = r["plot_min"], r["plot_max"]
        if not is_commercial_or_ind and idx == 0:
            ok = net_plot_sqm < 50.0
        elif not is_commercial_or_ind and idx in (1, 2):
            ok = 50.0 <= net_plot_sqm <= 100.0
        elif is_commercial_or_ind and idx in (0, 1):
            ok = net_plot_sqm <= 300.0
        else:
            ok = pmin < net_plot_sqm <= pmax
        if ok:
            bracket_rows.append(r)

    if not bracket_rows:
        return None, 0.0

    bracket_rows.sort(key=lambda x: x["max_ht_excl_stilt"])
    max_ht = bracket_rows[-1]["max_ht_excl_stilt"]
    for r in bracket_rows:
        if height_excl_stilt_m <= r["max_ht_excl_stilt"] + 1e-6:
            return r, max_ht
    return None, max_ht


def _lookup_table_iv_slab(effective_height_m: float) -> dict:
    slabs = RULES_CATALOG["table_iv_high_rise_2026"]["slabs"]
    for idx, s in enumerate(slabs):
        if idx == 0 and effective_height_m <= s["ht_max"] + 1e-6:
            return s
        if s["ht_min_excl"] < effective_height_m <= s["ht_max"] + 1e-6:
            return s
    return slabs[-1]


def evaluate_application(req: ComplianceEvaluationRequest, preserve_exact_id: bool = False) -> ComplianceReport:
    plot: PlotAndSiteInput = req.plot
    bldg: BuildingProposalInput = req.building
    xdoc: CrossDocValues = req.cross_doc or CrossDocValues()

    gaz_state = load_gazette_state()
    gaz_connected = bool(gaz_state.get("connected"))
    gaz_cards: Dict[str, dict] = gaz_state.get("active_rule_cards", {}) if gaz_connected else {}
    active_gazette_gos = [o["go_number"] for o in gaz_state.get("scraped_orders", [])] if gaz_connected else []

    def gaz_val(key: str, default_val: float) -> Tuple[float, Optional[dict]]:
        c = gaz_cards.get(key)
        if c is not None:
            return float(c["amended_value"]), c
        return float(default_val), None

    def apply_gazette_card(f: RuleFinding, card: Optional[dict]) -> RuleFinding:
        if not card:
            return f
        if card.get("is_extraordinary_amendment") or card["parameter_key"] in (
            "ev_fast_charging_bays_min_pct",
            "rooftop_solar_min_kwp_per_1000sqm_bua",
        ):
            f.recently_amended_by_gazette = bool(card.get("is_extraordinary_amendment"))
            f.gazette_go_number = card["go_number"]
            f.official_url = card.get("pdf_url") or f.official_url
            f.citation = f"{card['go_number']} dt {card['issue_date']} ({card['rule_clause']})"
            for st in f.amendment_timeline:
                if st.status == "ACTIVE_WINNER":
                    st.status = "SUPERSEDED"
            if not f.amendment_timeline:
                f.amendment_timeline.append(
                    AmendmentStep(
                        year_or_date="Baseline 2026",
                        document_title="Pre-Amendment Telangana Building Rules",
                        rule_summary=f"Baseline norm for {card['parameter_label']} was {card['baseline_value']} {card['unit']}.",
                        status="SUPERSEDED",
                    )
                )
            f.amendment_timeline.append(
                AmendmentStep(
                    year_or_date=card["issue_date"],
                    document_title=f"{card['go_number']} (Scraped from Telangana e-Gazette)",
                    rule_summary=(
                        f"Gazetted norm for {card['parameter_label']}: {card['amended_value']} {card['unit']} "
                        f"(Earlier: {card['previous_value']} {card['unit']})."
                    ),
                    status="ACTIVE_WINNER",
                    official_url=card.get("pdf_url"),
                )
            )
        return f

    findings: List[RuleFinding] = []
    conflicts: List[RuleFinding] = []
    cross_doc_audit: List[CrossDocAuditItem] = []
    escalations: List[OfficerEscalationItem] = []
    uploaded_set = {d.strip().upper() for d in bldg.uploaded_documents}

    def add_finding(f: RuleFinding):
        findings.append(f)
        if f.conflict_id or f.status == "CONFLICT_RESOLVED":
            conflicts.append(f)

    def add_escalation(code: str, title: str, reason: str, authority: str, citation: str, evidence: str, url_key: str = "GO_168_2012"):
        if any(e.escalation_code == code for e in escalations):
            return
        escalations.append(
            OfficerEscalationItem(
                escalation_code=code,
                title=title,
                statutory_reason=reason,
                routing_authority=authority,
                citation=citation,
                evidence_summary=evidence,
            )
        )
        add_finding(
            RuleFinding(
                rule_id=code,
                category="Officer Escalation & Discretion",
                title=title,
                status="OFFICER_REVIEW",
                severity="HIGH",
                required_value="Human Statutory Officer Scrutiny",
                proposed_value=evidence,
                explanation=reason,
                remediation=f"Dossier automatically routed to {authority} with full document provenance.",
                citation=citation,
                official_url=OFFICIAL_GO_URLS.get(url_key),
            )
        )

    # =========================================================================
    # MODULE 0: CROSS-DOCUMENT CONSISTENCY & RECONCILIATION (LOGIC-XDOC-001..008)
    # =========================================================================
    deed_area = xdoc.sale_deed_plot_area_sqm if xdoc.sale_deed_plot_area_sqm is not None else plot.gross_plot_area_sqm
    survey_area = xdoc.survey_plan_measured_area_sqm if xdoc.survey_plan_measured_area_sqm is not None else plot.gross_plot_area_sqm
    arch_area = xdoc.arch_plan_gross_plot_area_sqm if xdoc.arch_plan_gross_plot_area_sqm is not None else plot.gross_plot_area_sqm
    effective_gross_plot_sqm = round(min(deed_area, survey_area, plot.gross_plot_area_sqm), 2)

    area_variance_pct = abs(deed_area - survey_area) / max(deed_area, 1.0) * 100.0
    if area_variance_pct > 5.0:
        x_area_status = "OFFICER_REVIEW"
        x_area_note = (
            f"Sale Deed ({deed_area:.2f} sq.m) and Physical Survey ({survey_area:.2f} sq.m) differ by "
            f"{area_variance_pct:.1f}% (> 5% statutory threshold). Lower extent {effective_gross_plot_sqm:.2f} sq.m adopted pending physical verification."
        )
        add_escalation(
            "ESC-03",
            "Sale Deed vs. Survey Extent Variance > 5%",
            x_area_note,
            "Assistant City Planner (ACP) & Revenue Surveyor",
            "BuildNow Scrutiny Manual & G.O.Ms.No.168/2012 Rule 5(f)",
            f"Deed: {deed_area:.2f} sq.m vs Survey: {survey_area:.2f} sq.m ({area_variance_pct:.1f}% variance)",
        )
    elif arch_area > min(deed_area, survey_area) * 1.005:
        x_area_status = "DISCREPANCY"
        x_area_note = (
            f"Architectural Plan claims {arch_area:.2f} sq.m, exceeding lower of Sale Deed ({deed_area:.2f} sq.m) "
            f"and Survey ({survey_area:.2f} sq.m). Scrutinizer enforces {effective_gross_plot_sqm:.2f} sq.m."
        )
        add_finding(
            RuleFinding(
                rule_id="LOGIC-XDOC-001",
                category="Cross-Document Audit",
                title="3-Way Plot Area Discrepancy (Architectural Plan Over-Claim)",
                status="VIOLATION",
                severity="HIGH",
                required_value=f"<= {min(deed_area, survey_area):.2f} sq.m (min of Deed & Survey)",
                proposed_value=f"{arch_area:.2f} sq.m claimed in Architectural Plan",
                explanation=x_area_note,
                remediation=f"Revise Architectural Area Statement gross plot extent to {min(deed_area, survey_area):.2f} sq.m.",
                citation="BuildNow Checklist & G.O.Ms.No.168/2012 Rule 5(f)(i)",
                page_ref="Page 10",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )
    else:
        x_area_status = "MATCHED"
        x_area_note = f"Sale Deed, Survey Sketch, and Architectural Plan reconcile cleanly at {effective_gross_plot_sqm:.2f} sq.m."

    cross_doc_audit.append(
        CrossDocAuditItem(
            check_id="LOGIC-XDOC-001",
            parameter="Plot Area Extent (3-Way Reconciliation)",
            sale_deed_value=f"{deed_area:.2f} sq.m",
            survey_plan_value=f"{survey_area:.2f} sq.m",
            arch_plan_value=f"{arch_area:.2f} sq.m",
            status=x_area_status,
            adopted_statutory_value=f"{effective_gross_plot_sqm:.2f} sq.m",
            finding_note=x_area_note,
            citation="G.O.Ms.No.168/2012 Rule 5(f)(i)",
        )
    )

    # Statutory Road Width Conversion (Rule 5(f)(xvii)) & Cross-Doc Road Check
    declared_road_m = statutory_road_width_m(plot.road_width_value, plot.road_width_unit)
    deed_road_m = (
        xdoc.sale_deed_road_width_m
        if xdoc.sale_deed_road_width_m is not None
        else (statutory_road_width_m(xdoc.sale_deed_road_width_ft, "FT") if xdoc.sale_deed_road_width_ft else declared_road_m)
    )
    survey_road_m = xdoc.survey_plan_road_width_m if xdoc.survey_plan_road_width_m is not None else deed_road_m
    effective_road_m = min(declared_road_m, deed_road_m, survey_road_m)

    if abs(declared_road_m - min(deed_road_m, survey_road_m)) > 0.25:
        cross_doc_audit.append(
            CrossDocAuditItem(
                check_id="LOGIC-XDOC-002",
                parameter="Abutting Existing Road Width",
                sale_deed_value=f"{deed_road_m:.1f} m",
                survey_plan_value=f"{survey_road_m:.1f} m",
                arch_plan_value=f"{declared_road_m:.1f} m (Form/Plan)",
                status="DISCREPANCY",
                adopted_statutory_value=f"{effective_road_m:.1f} m",
                finding_note=(
                    f"Application claims {declared_road_m:.1f}m road, whereas Sale Deed / Survey schedule records "
                    f"{min(deed_road_m, survey_road_m):.1f}m. Existing ground road width governs Table-II/III/IV eligibility."
                ),
                citation="G.O.Ms.No.168/2012 Rule 4(a) & Rule 5(f)(xvii), Pages 7 & 11",
            )
        )
        add_finding(
            RuleFinding(
                rule_id="LOGIC-XDOC-002",
                category="Cross-Document Audit",
                title="Abutting Road Width Mismatch Across Sale Deed vs. Plan",
                status="VIOLATION",
                severity="CRITICAL",
                required_value=f"Consistent road width ({effective_road_m:.1f}m recorded in Sale Deed/Survey)",
                proposed_value=f"{declared_road_m:.1f}m declared in Architectural Plan / Form",
                explanation=(
                    f"Architectural Plan / Application declares a {declared_road_m:.1f}m road to unlock higher height/commercial category, "
                    f"but Registered Sale Deed / Survey records {min(deed_road_m, survey_road_m):.1f}m road."
                ),
                remediation=(
                    f"Design to {effective_road_m:.1f}m road norms OR surrender road-widening strip via Registered Gift Deed under Rule 16(a) / Rule 5(f)(xiii)."
                ),
                citation="G.O.Ms.No.168/2012 Rule 4(a) & Rule 5(f)(xvii)",
                page_ref="Pages 7, 11",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )
    else:
        cross_doc_audit.append(
            CrossDocAuditItem(
                check_id="LOGIC-XDOC-002",
                parameter="Abutting Existing Road Width",
                sale_deed_value=f"{deed_road_m:.1f} m",
                survey_plan_value=f"{survey_road_m:.1f} m",
                arch_plan_value=f"{declared_road_m:.1f} m",
                status="MATCHED",
                adopted_statutory_value=f"{effective_road_m:.1f} m (Rule 5(f)(xvii) MKS)",
                finding_note="Road width matches across Title Schedule, Survey Plan, and Architectural Drawing.",
                citation="G.O.Ms.No.168/2012 Rule 5(f)(xvii), Page 11",
            )
        )

    # Survey Number Cross-Check (LOGIC-XDOC-003)
    s_deed = (xdoc.sale_deed_survey_no or plot.survey_no).strip()
    s_surv = (xdoc.survey_plan_survey_no or plot.survey_no).strip()
    s_arch = (xdoc.arch_plan_survey_no or plot.survey_no).strip()
    if len({s_deed.lower(), s_surv.lower(), s_arch.lower()}) > 1:
        cross_doc_audit.append(
            CrossDocAuditItem(
                check_id="LOGIC-XDOC-003",
                parameter="Revenue Survey Number Consistency",
                sale_deed_value=s_deed,
                survey_plan_value=s_surv,
                arch_plan_value=s_arch,
                status="DISCREPANCY",
                adopted_statutory_value=s_deed,
                finding_note="Survey number mismatch detected across Ownership Deed, Survey Sketch, and Plan Title Block.",
                citation="BuildNow Checklist Group A & B",
            )
        )
        add_finding(
            RuleFinding(
                rule_id="LOGIC-XDOC-003",
                category="Cross-Document Audit",
                title="Survey Number Mismatch Across Submitted Documents",
                status="VIOLATION",
                severity="CRITICAL",
                required_value=f"Exact match with Sale Deed ({s_deed})",
                proposed_value=f"Deed: {s_deed} | Survey: {s_surv} | Plan: {s_arch}",
                explanation="Revenue Survey Number in Architectural Plan / Survey does not match Registered Sale Deed.",
                remediation="Rectify Title Block or upload Registered Rectification Deed / Revenue Correlation Certificate.",
                citation="BuildNow Applicant Checklist Group A",
                official_url=OFFICIAL_GO_URLS["BUILDNOW_PORTAL"],
            )
        )
    else:
        cross_doc_audit.append(
            CrossDocAuditItem(
                check_id="LOGIC-XDOC-003",
                parameter="Revenue Survey Number Consistency",
                sale_deed_value=s_deed,
                survey_plan_value=s_surv,
                arch_plan_value=s_arch,
                status="MATCHED",
                adopted_statutory_value=s_deed,
                finding_note="Survey Number verified identical across Title Deed, Revenue Sketch, and Plan.",
                citation="BuildNow Checklist Group A",
            )
        )

    # Owner vs Applicant JDA Check (LOGIC-XDOC-006)
    owner_nm = (xdoc.sale_deed_owner_name or plot.owner_name or plot.applicant_name).strip()
    owner_norm = " ".join(owner_nm.lower().split())
    app_norm = " ".join(plot.applicant_name.strip().lower().split())
    same_entity = (owner_norm == app_norm) or (len(owner_norm) >= 6 and owner_norm in app_norm) or (len(app_norm) >= 6 and app_norm in owner_norm)
    if not same_entity and "REGISTERED_JDA" not in uploaded_set:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-XDOC-006",
                category="Cross-Document Audit",
                title="Applicant Differs from Sale Deed Owner Without Registered JDA",
                status="MISSING_DOCUMENT",
                severity="HIGH",
                required_value="Registered Joint Development Agreement (JDA) / GPA / Lease",
                proposed_value=f"Owner: {owner_nm} vs Applicant: {plot.applicant_name}",
                explanation="Applicant name differs from Registered Sale Deed purchaser and no attested Registered JDA is attached.",
                remediation="Upload attested Registered Joint Development Agreement (JDA) under Rule 5(f)(xviii)(d).",
                citation="G.O.Ms.No.168/2012 Rule 5(f)(xviii)(d), Page 12",
                page_ref="Page 12",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    # Parking & Height Geometry Sum Cross-Checks (LOGIC-XDOC-004 & 005)
    if (
        xdoc.arch_plan_claimed_parking_sqm is not None
        and xdoc.arch_plan_computed_net_parking_sqm is not None
        and abs(xdoc.arch_plan_claimed_parking_sqm - xdoc.arch_plan_computed_net_parking_sqm) > 5.0
    ):
        add_finding(
            RuleFinding(
                rule_id="LOGIC-XDOC-004",
                category="Cross-Document Audit",
                title="Area Statement Parking Claim vs. Net Parking Floor Geometry Mismatch",
                status="VIOLATION",
                severity="HIGH",
                required_value=f"{xdoc.arch_plan_computed_net_parking_sqm:.1f} sq.m net bay area",
                proposed_value=f"{xdoc.arch_plan_claimed_parking_sqm:.1f} sq.m claimed in schedule",
                explanation="Declared parking area in Area Statement exceeds net usable parking bays after deducting utilities/ramps.",
                remediation="Reconcile Parking Area Schedule with net parking floor layout drawings.",
                citation="G.O.Ms.No.168/2012 Rule 13(c), Pages 18-20",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    if (
        xdoc.arch_plan_section_total_height_m is not None
        and xdoc.arch_plan_floor_heights_sum_m is not None
        and abs(xdoc.arch_plan_section_total_height_m - xdoc.arch_plan_floor_heights_sum_m) > 0.25
    ):
        add_finding(
            RuleFinding(
                rule_id="LOGIC-XDOC-005",
                category="Cross-Document Audit",
                title="Section Drawing Total Height vs. Floor-by-Floor Height Sum Mismatch",
                status="VIOLATION",
                severity="HIGH",
                required_value=f"{xdoc.arch_plan_floor_heights_sum_m:.2f} m (sum of floor heights)",
                proposed_value=f"{xdoc.arch_plan_section_total_height_m:.2f} m declared on Section",
                explanation="Declared building height in Section drawing does not equal the arithmetic sum of floor-to-floor heights.",
                remediation="Correct vertical dimension chain in Section AA' drawing.",
                citation="G.O.Ms.No.168/2012 Rule 2(e), Page 3",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    if xdoc.lowest_ocr_confidence < 0.85 and not xdoc.architect_confirmed_low_ocr:
        add_escalation(
            "ESC-25",
            "Low OCR Confidence (< 85%) on Scanned Blueprint Callouts",
            f"Uploaded drawing has OCR dimension confidence {xdoc.lowest_ocr_confidence * 100:.0f}% (< 85%) without manual architect confirmation.",
            "Architect Confirmation / Scrutiny Officer Visual Check",
            "NirmanSetu Zero-Hallucination Safety Protocol",
            f"Lowest dimension callout confidence = {xdoc.lowest_ocr_confidence * 100:.0f}%",
        )

    # Net Plot Area Calculation
    splay_area_sqm = 0.5 * (plot.corner_splay_provided_m ** 2) if plot.is_corner_plot else 0.0
    computed_net_plot_sqm = round(max(effective_gross_plot_sqm - plot.road_widening_surrender_sqm - splay_area_sqm, 1.0), 2)
    net_plot_sqm = round(plot.net_plot_area_sqm, 2) if plot.net_plot_area_sqm is not None else computed_net_plot_sqm
    if plot.net_plot_area_sqm is not None and plot.net_plot_area_sqm > computed_net_plot_sqm + 1.0:
        net_plot_sqm = computed_net_plot_sqm

    # =========================================================================
    # MODULE 1: JURISDICTION, 2026 CURE 3-CORP SPLIT & BUILDNOW PATHWAY
    # =========================================================================
    village_low = plot.revenue_village.strip().lower()
    locality_low = plot.locality.strip().lower()
    in_fcda = village_low in FCDA_56_VILLAGES

    auto_in_cure, resolved_zone, resolved_corp = resolve_cure_corporation(
        plot.locality, plot.revenue_village, plot.mandal, plot.cure_zone
    )
    in_cure = plot.in_cure_region if plot.in_cure_region is not None else auto_in_cure

    total_upper_floors = (
        bldg.total_above_ground_floors_incl_podium
        if bldg.total_above_ground_floors_incl_podium is not None
        else (bldg.above_ground_habitable_floors + (bldg.podium_floors_count if bldg.has_podium_parking else 0))
    )

    if plot.jurisdiction_boundary_ambiguous:
        add_escalation(
            "ESC-01",
            "Ambiguous Geo-Boundary Between CURE / HMDA / FCDA",
            "Plot survey boundary lies across or lacks verified GIS mapping between CURE Municipal Corporation, HMDA Extended, or FCDA limits.",
            "Town Planning GIS Scrutiny Officer",
            "G.O.Ms.No.55 dt 11-02-2026 & G.O.Ms.No.69 dt 12-03-2025",
            f"{plot.revenue_village}, {plot.mandal} ({plot.survey_no})",
            "GO_55_2026",
        )

    if in_fcda:
        planning_authority = "Future City Development Authority (FCDA)"
        sanctioning_authority = "Commissioner, FCDA"
        corp_label = "FCDA (56 Notified Villages — G.O.Ms.No.69/2025)"
    elif in_cure:
        planning_authority = "HMDA & CURE Municipal Corporation"
        corp_label = resolved_corp
        if plot.application_type == "LAYOUT_APPROVAL":
            sanctioning_authority = "Metropolitan Commissioner, HMDA (All CURE Layouts — G.O.Ms.No.45/2026)"
        elif total_upper_floors <= 10:
            sanctioning_authority = f"Commissioner, {resolved_corp} (<= 10 Floors Delegation — G.O.Ms.No.45/2026)"
        else:
            sanctioning_authority = f"Metropolitan Commissioner, HMDA (> 10 Floors CURE Delegation, Revenue Shared with {resolved_corp})"

        # Record CONF-04 Conflict Resolution Card!
        add_finding(
            RuleFinding(
                rule_id="LOGIC-JUR-012",
                category="Jurisdiction & Authority (2026 CURE)",
                title="2026 CURE 3-Corporation & 10-Floor Authority Delegation",
                status="CONFLICT_RESOLVED",
                severity="INFO",
                required_value=f"<=10 Floors -> {resolved_corp}; >10 Floors & Layouts -> HMDA",
                proposed_value=f"{plot.locality} ({resolved_zone}), {total_upper_floors} above-ground floors -> {sanctioning_authority}",
                explanation=(
                    f"Resolved 3-step statutory amendment chain: Replaced single GHMC/27-ULB regime with {resolved_corp} "
                    f"under G.O.Ms.No.55 (11-02-2026) and routed {total_upper_floors}-floor building under G.O.Ms.No.45 (05-02-2026)."
                ),
                citation="G.O.Ms.No.45 dt 05-02-2026 & G.O.Ms.No.55 dt 11-02-2026, Pages 1-2",
                page_ref="Pages 1-2",
                official_url=OFFICIAL_GO_URLS["GO_55_2026"],
                conflict_id="CONF-04",
                amendment_timeline=[
                    AmendmentStep(
                        year_or_date="07-04-2012",
                        document_title="G.O.Ms.No.168/2012 Rule 2(a)",
                        rule_summary="Single GHMC inside core city; 27 separate ULBs / HMDA outside.",
                        status="SUPERSEDED",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    ),
                    AmendmentStep(
                        year_or_date="03-12-2025",
                        document_title="G.O.Ms.No.264/2025",
                        rule_summary="Merged 27 surrounding ULBs into a single expanded GHMC.",
                        status="SUPERSEDED",
                    ),
                    AmendmentStep(
                        year_or_date="11-02-2026",
                        document_title="G.O.Ms.No.45 & G.O.Ms.No.55 of 2026",
                        rule_summary=f"Split CURE into GHMC, Cyberabad MC & Malkajgiri MC; ULBs sanction <=10 floors, HMDA sanctions >10 floors & all layouts.",
                        status="ACTIVE_WINNER",
                        official_url=OFFICIAL_GO_URLS["GO_55_2026"],
                    ),
                ],
            )
        )
    else:
        planning_authority = "HMDA (Extended Metropolitan Area — G.O.Ms.No.68/2025)"
        corp_label = "HMDA Extended ULB / Gram Panchayat"
        if bldg.total_physical_height_m >= 21.0 or net_plot_sqm > 1000.0:
            sanctioning_authority = "Metropolitan Commissioner, HMDA"
        else:
            sanctioning_authority = "Concerned Municipality / GP within HMDA (BuildNow Delegation)"

    # Digitized BuildNow LTP License Check (Cir. Memo 7860/2026/Plg dt 01-10-2026)
    if plot.application_date > "2026-11-30" and not bldg.ltp_license_digitized_on_buildnow:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-JUR-002",
                category="Jurisdiction & Authority (2026 CURE)",
                title="Architect / Structural Engineer BuildNow Digitized LTP License",
                status="VIOLATION",
                severity="HIGH",
                required_value="Digitized LTP License on ltp.buildnow.telangana.gov.in (post 30-11-2026)",
                proposed_value="Legacy non-digitized LTP license",
                explanation="Per Circular Memo No. 7860/2026/Plg dt 01-10-2026, all LTPs signing plans after 30-11-2026 must hold digitized BuildNow licenses.",
                remediation="Complete online LTP license digitization on ltp.buildnow.telangana.gov.in before submission.",
                citation="Circular Memo No. 7860/2026/Plg dt 01-10-2026",
                official_url=OFFICIAL_GO_URLS["BUILDNOW_PORTAL"],
            )
        )

    # Disqualifiers for Instant Registration / Instant Approval
    in_go111 = village_low in GO_111_CATCHMENT_VILLAGES or plot.master_plan_zone == "BIO_CONSERVATION_GO111"
    in_rci_drdl = plot.in_rci_drdl_1500m_zone or plot.in_rci_drdl_120m_link_road_row or village_low in RCI_DRDL_12_VILLAGES
    in_hakimpet = plot.in_hakimpet_air_funnel or (village_low in HAKIMPET_FUNNEL_VILLAGES and plot.hakimpet_funnel_distance_km is not None)
    rule_3_triggered = any([
        plot.abuts_water_body,
        plot.overlaps_ftl_or_mfl_bed,
        in_go111,
        in_rci_drdl,
        in_hakimpet,
        plot.has_ht_line_crossing,
        plot.in_heritage_precinct,
        (plot.distance_from_asi_monument_m is not None and plot.distance_from_asi_monument_m <= 200.0),
        (plot.distance_from_notified_religious_m is not None and plot.distance_from_notified_religious_m <= 300.0),
        (plot.distance_from_defense_boundary_m is not None and plot.distance_from_defense_boundary_m <= 500.0),
    ])

    disqualified_instant = any([
        bldg.occupancy_category != "INDIVIDUAL_RESIDENTIAL",
        plot.layout_status == "UNAPPROVED_PLOT" and plot.registered_sale_deed_date > "2020-08-26",
        rule_3_triggered,
        plot.road_widening_surrender_sqm > 0,
        bldg.uses_tdr,
        bldg.claims_setback_transfer,
    ])

    if not disqualified_instant and effective_gross_plot_sqm <= 62.71 and bldg.total_physical_height_m <= 7.0:
        pathway = "INSTANT_REGISTRATION"
        pathway_label = "Pathway 1: Instant Registration (<= 75 sq.yds & <= 7m Individual Residential)"
        sla_days = "Instant Online Certificate (Rs. 1 Token Fee; 15-Day Post-Verification)"
    elif not disqualified_instant and effective_gross_plot_sqm <= 500.0 and bldg.height_excl_stilt_or_podium_m <= 10.0:
        pathway = "INSTANT_APPROVAL"
        pathway_label = "Pathway 2: Instant Self-Certified Approval (75 sq.yds - 500 sq.m & <= 10m Ind. Residential)"
        sla_days = "Instant Online Permit (15-21 Days Post-Verification Window)"
    else:
        pathway = "SINGLE_WINDOW"
        pathway_label = "Pathway 3: BuildNow Single-Window Technical Scrutiny"
        sla_days = "21 Days Total SLA (Shortfall max 10 days; Applicant compliance 15 days; Deemed Approval Day 22)"

    add_finding(
        RuleFinding(
            rule_id="LOGIC-PATH-001",
            category="Jurisdiction & Authority (2026 CURE)",
            title="Statutory BuildNow Approval Pathway Classification",
            status="PASS",
            severity="INFO",
            required_value="Valid TG-bPASS / BuildNow Statutory Track",
            proposed_value=pathway_label,
            explanation=f"Application routed to {pathway_label} on BuildNow portal (TG-bPASS closed 15-12-2025). SLA: {sla_days}.",
            citation="TG-bPASS Act 2020 & G.O.Ms.No.62/2020 Pages 2-4",
            page_ref="Pages 2-4",
            official_url=OFFICIAL_GO_URLS["GO_62_2020"],
        )
    )

    # =========================================================================
    # MODULE 2: MASTER PLAN ZONING, SPECIAL CORRIDORS & NOVEL USES
    # =========================================================================
    if plot.in_orrgc_1km_belt:
        master_plan_name = "ORR Growth Corridor Special Regulations (G.O.Ms.No.470/2008 & G.O.9/2016)"
    elif plot.in_erstwhile_mch_core:
        master_plan_name = "Revised MCH Core Area Development Plan (G.O.Ms.No.363/2010)"
    elif locality_low in {"gachibowli", "madhapur", "kondapur", "raidurg", "raidurgam", "nanakramguda", "manikonda"}:
        master_plan_name = "Cyberabad Development Authority (CDA) Master Plan (G.O.Ms.No.538/2001) + MDP-2031"
    elif in_fcda:
        master_plan_name = "FCDA Special Development Area (G.O.Ms.No.69/2025)"
    else:
        master_plan_name = "HMDA Metropolitan Development Plan 2031 (G.O.Ms.No.33/2013)"

    if bldg.occupancy_category == "NOVEL_UNLISTED_USE":
        add_escalation(
            "ESC-05",
            "Novel / Unlisted Building Activity Not Enumerated in Master Plan Zoning Table",
            (
                f"Proposed activity '{bldg.novel_use_description or 'Novel Hybrid Facility'}' is not explicitly listed in Column-I or Column-II "
                f"of Master Plan Zoning Regulations. Per G.O.Ms.No.363/2010 Page 5 & G.O.Ms.No.33/2013, unlisted similar uses require explicit "
                f"Metropolitan Commissioner / Government stipulation."
            ),
            "Metropolitan Commissioner, HMDA / MA&UD Dept",
            "G.O.Ms.No.363/2010 Page 5 & G.O.Ms.No.33/2013 Section 1.2",
            bldg.novel_use_description or "Novel Unlisted Occupancy",
            "GO_363_2010",
        )

    if plot.is_dedicated_park_or_open_space or plot.master_plan_zone == "WATER_BODY_PROTECTED":
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ZONE-004",
                category="Master Plan & Land Use Zoning",
                title="Protected Zone / Layout Open Space Construction Prohibition",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value="Zero private construction; Protected Zone (No CLU permissible)",
                proposed_value=f"{bldg.occupancy_category} ({bldg.total_habitable_bua_sqm:.0f} sq.m BUA)",
                explanation="Designated Parks, Layout Open Spaces, and Water Body/Buffer Protected Zones carry a 100% ban on construction and Change of Land Use (CLU).",
                remediation="Site is statutorily non-buildable under MDP-2031 Protected Zone rules.",
                citation="G.O.Ms.No.33/2013 Page 7 & Page 15",
                page_ref="Pages 7, 15",
                official_url=OFFICIAL_GO_URLS["GO_33_2013"],
            )
        )

    # Specific Zone Checks
    ground_cov_pct = (bldg.plinth_ground_coverage_sqm / max(net_plot_sqm, 1.0)) * 100.0
    if plot.master_plan_zone == "R3_URBAN_CENTERS":
        r3_cap = 15.0 if bldg.occupancy_category in ("INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT", "GROUP_HOUSING") else 18.0
        if bldg.height_excl_stilt_or_podium_m > r3_cap:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ZONE-R3",
                    category="Master Plan & Land Use Zoning",
                    title="MDP-2031 R3 Urban Center Zone Height Cap",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value=f"<= {r3_cap:.1f} m in R3 Zone",
                    proposed_value=f"{bldg.height_excl_stilt_or_podium_m:.1f} m",
                    explanation=f"MDP-2031 R3 Zone caps height at {r3_cap:.1f}m (Zoning regulations prevail over general building rules).",
                    remediation=f"Reduce building height to <= {r3_cap:.1f}m or obtain prior CLU.",
                    citation="G.O.Ms.No.33/2013 Pages 9-10 & 26",
                    official_url=OFFICIAL_GO_URLS["GO_33_2013"],
                )
            )
    elif plot.master_plan_zone == "R4_GRAMAKANTAM_300M" and bldg.height_excl_stilt_or_podium_m > 10.0:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ZONE-R4",
                category="Master Plan & Land Use Zoning",
                title="MDP-2031 R4 Gramakantam + 300m Belt Height Cap",
                status="VIOLATION",
                severity="HIGH",
                required_value="<= 10.0 m max height",
                proposed_value=f"{bldg.height_excl_stilt_or_podium_m:.1f} m",
                explanation="R4 Gramakantam + 300m natural expansion belt restricts all buildings to 10.0m height.",
                remediation="Reduce height to <= 10.0m.",
                citation="G.O.Ms.No.33/2013 Section 1.2.3, Pages 6 & 10",
                official_url=OFFICIAL_GO_URLS["GO_33_2013"],
            )
        )
    elif plot.master_plan_zone == "PERI_URBAN":
        is_res_pu = bldg.occupancy_category in ("INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT", "GROUP_HOUSING")
        pu_ht_cap = 15.0 if is_res_pu else 18.0
        pu_cov_cap = 25.0 if is_res_pu else 15.0
        if bldg.height_excl_stilt_or_podium_m > pu_ht_cap or ground_cov_pct > pu_cov_cap:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ZONE-PU",
                    category="Master Plan & Land Use Zoning",
                    title="Peri-Urban Zone Ground Coverage & Height Restriction",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value=f"Coverage <= {pu_cov_cap:.0f}% & Height <= {pu_ht_cap:.1f} m",
                    proposed_value=f"Coverage {ground_cov_pct:.1f}% & Height {bldg.height_excl_stilt_or_podium_m:.1f} m",
                    explanation="Peri-Urban Zone enforces low-density ground coverage and height caps under MDP-2031.",
                    remediation=f"Limit footprint to <= {pu_cov_cap:.0f}% of plot area and height to <= {pu_ht_cap:.1f}m.",
                    citation="G.O.Ms.No.33/2013 Pages 10-11",
                    official_url=OFFICIAL_GO_URLS["GO_33_2013"],
                )
            )
    elif plot.master_plan_zone == "MANUFACTURING_INDUSTRIAL":
        if bldg.occupancy_category == "HOSTEL_DORMITORY":
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ZONE-IND-HOSTEL",
                    category="Master Plan & Land Use Zoning",
                    title="Hostel / Dormitory inside Manufacturing (Industrial) Zone",
                    status="CONFLICT_RESOLVED",
                    severity="INFO",
                    required_value="Permitted vide G.O.Ms.No.148/2024",
                    proposed_value="Hostel / Dormitory in Industrial Zone",
                    explanation="MDP-2031 (2013) originally prohibited Hostels in Industrial Zones; G.O.Ms.No.148 (24-09-2024) amended GHMC & HMDA zoning to permit Hostels & Dormitories.",
                    citation="G.O.Ms.No.148 dt 24-09-2024",
                    official_url=OFFICIAL_GO_URLS["GO_148_2024"],
                    conflict_id="CONF-12",
                    amendment_timeline=[
                        AmendmentStep(
                            year_or_date="24-01-2013",
                            document_title="G.O.Ms.No.33/2013 Table 1.6 Page 13",
                            rule_summary="Prohibited Hotels and Hostels in Manufacturing Zone.",
                            status="SUPERSEDED",
                            official_url=OFFICIAL_GO_URLS["GO_33_2013"],
                        ),
                        AmendmentStep(
                            year_or_date="24-09-2024",
                            document_title="G.O.Ms.No.148/2024 (Reform-4)",
                            rule_summary="Permits Hostels and Dormitories inside Industrial/Manufacturing Zones.",
                            status="ACTIVE_WINNER",
                            official_url=OFFICIAL_GO_URLS["GO_148_2024"],
                        ),
                    ],
                )
            )
        elif bldg.occupancy_category in ("RESIDENTIAL_APARTMENT", "HOTEL_HOSPITALITY", "SCHOOL_EDUCATIONAL"):
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ZONE-IND-BAN",
                    category="Master Plan & Land Use Zoning",
                    title="Non-Permitted Residential/Hotel/School Use in Manufacturing Zone",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Industrial / IT-ITES / Warehouse / Dormitory (G.O.148/2024) only",
                    proposed_value=bldg.occupancy_category,
                    explanation=f"{bldg.occupancy_category} is prohibited inside Manufacturing/Industrial Zone under MDP-2031 Table 1.6.",
                    remediation="Apply for formal Change of Land Use (CLU) from HMDA/Government before building application.",
                    citation="G.O.Ms.No.33/2013 Page 13",
                    official_url=OFFICIAL_GO_URLS["GO_33_2013"],
                )
            )
    elif plot.master_plan_zone in ("CORE_RESIDENTIAL", "R1_CONTIGUOUS_URBAN", "R2_URBAN_NODES"):
        if bldg.occupancy_category == "HOTEL_HOSPITALITY" and not plot.abuts_notified_commercial_road:
            if plot.master_plan_zone == "CORE_RESIDENTIAL":
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-ZONE-MCH-RES",
                        category="Master Plan & Land Use Zoning",
                        title="Hotel / Commercial Hospitality in MCH Core Residential Zone",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value="Notified Commercial Road (G.O.102/2021) or Commercial Zone",
                        proposed_value="Hotel on non-notified residential road",
                        explanation="Hotels/Restaurants are prohibited in MCH Core Residential Zone unless abutting a notified commercial road.",
                        remediation="Verify commercial road notification under G.O.Ms.No.102/2021 or obtain CLU.",
                        citation="G.O.Ms.No.363/2010 Pages 5-7",
                        official_url=OFFICIAL_GO_URLS["GO_363_2010"],
                    )
                )
            elif net_plot_sqm <= 2000.0 or effective_road_m < 18.0:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-ZONE-R1-HOTEL",
                        category="Master Plan & Land Use Zoning",
                        title="Hotel Plot & Road Threshold in R1/R2 Residential Zone",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value="Plot > 2000 sq.m AND Road >= 18.0 m (or Multiple-Use >= 4000 sq.m on 30m road)",
                        proposed_value=f"Plot {net_plot_sqm:.0f} sq.m on {effective_road_m:.1f} m road",
                        explanation="Under MDP-2031 R1/R2 Zone, Hotels require plot > 2000 sq.m and road >= 18.0m.",
                        remediation="Requires Commercial/Multiple-Use zoning or >= 18m road and > 2000 sq.m site.",
                        citation="G.O.Ms.No.33/2013 Page 8",
                        official_url=OFFICIAL_GO_URLS["GO_33_2013"],
                    )
                )

    # ORR Growth Corridor 1km Belt Rules (G.O.470/2008)
    if plot.in_orrgc_1km_belt:
        if bldg.occupancy_category in ("STANDALONE_INDUSTRY", "FLATTED_INDUSTRY"):
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ORR-001",
                    category="Master Plan & Land Use Zoning",
                    title="ORR Growth Corridor (1km Belt) New Industry Prohibition",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="No new or expanded industries inside 1km ORRGC belt",
                    proposed_value=bldg.occupancy_category,
                    explanation="Regulation 3 of G.O.Ms.No.470/2008 prohibits new industries within the 1 km ORR Growth Corridor.",
                    citation="G.O.Ms.No.470/2008 Regulation 3, Page 4",
                    official_url=OFFICIAL_GO_URLS["GO_470_2008"],
                )
            )
        if bldg.occupancy_category != "INDIVIDUAL_RESIDENTIAL" and (net_plot_sqm < 1000.0 or effective_road_m < 12.0):
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ORR-002",
                    category="Master Plan & Land Use Zoning",
                    title="ORRGC Minimum Plot Size (1000 sq.m) & Road Width (40 ft)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="Plot >= 1000 sq.m & Road >= 12.0m (18.0m for commercial)",
                    proposed_value=f"Plot {net_plot_sqm:.1f} sq.m & Road {effective_road_m:.1f} m",
                    explanation="Regulation 4 of G.O.Ms.No.470/2008 mandates >=1000 sq.m plot & >=40ft road for apartments/non-residential in ORRGC.",
                    citation="G.O.Ms.No.470/2008 Regulation 4, Page 5",
                    official_url=OFFICIAL_GO_URLS["GO_470_2008"],
                )
            )
        if plot.abuts_orr_directly and bldg.front_setback_m < 15.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ORR-003",
                    category="Master Plan & Land Use Zoning",
                    title="15.0m Mandatory Tree-Planted Buffer Along ORR Right-of-Way",
                    status="VIOLATION",
                    severity="CRITICAL",
                    required_value=">= 15.0 m no-build green buffer from ORR RoW",
                    proposed_value=f"{bldg.front_setback_m:.2f} m front setback",
                    explanation="Sites directly abutting ORR RoW must leave a 15.0m tree-planted buffer with zero ramps, transformers, or direct ORR access.",
                    remediation="Increase front open buffer along ORR edge to >= 15.0m and take access via designated service road.",
                    citation="G.O.Ms.No.470/2008 Regulation 6, Page 6",
                    official_url=OFFICIAL_GO_URLS["GO_470_2008"],
                )
            )

    # Rock Formation & >=25% Natural Terrain Slope (G.O.33/2013 Page 19 -> ESC-12 & ESC-13)
    if plot.natural_terrain_slope_pct >= 25.0 or plot.has_rock_formation_grading:
        add_escalation(
            "ESC-13",
            "Heritage Rock Formation & >= 25% Natural Slope Grading Variance",
            (
                f"Plot has natural terrain slope of {plot.natural_terrain_slope_pct:.1f}% (>= 25% statutory cutoff) / rock formations. "
                f"MDP-2031 (G.O.Ms.No.33/2013 Page 19 Clauses f & h) prohibits stripping/grading slopes >= 25% without a specific HMDA Variance Approval, "
                f"and Rule 2(e) / G.O.103/2021 Rule 7(b)(xv) require officer verification of average ground datum."
            ),
            "HMDA Environmental & Town Planning Variance Committee",
            "G.O.Ms.No.33/2013 Page 19 & G.O.Ms.No.103/2021 Page 2",
            f"Slope: {plot.natural_terrain_slope_pct:.1f}%, Rock Grading: {plot.has_rock_formation_grading}",
            "GO_33_2013",
        )

    if plot.plot_polygon_shape in ("IRREGULAR_MULTI_SEGMENT", "ACUTE_TRIANGULAR"):
        add_escalation(
            "ESC-03B",
            "Irregular Multi-Segment / Acute Polygon Building Envelope Assignment",
            f"Plot shape is '{plot.plot_polygon_shape}'; assigning Front, Rear, and Side faces requires ACP scrutiny verification of architect building envelope.",
            "Assistant City Planner (ACP)",
            "G.O.Ms.No.168/2012 Rule 5(f)",
            f"Polygon geometry: {plot.plot_polygon_shape}",
            "GO_168_2012",
        )

    if bldg.has_shared_continuous_basement_across_owners:
        add_escalation(
            "ESC-16",
            "Common Continuous Basement Across Adjoining Plots of Different Owners",
            "Rule 13(c)(v) permits shared continuous cellars across adjoining plots only upon legal & structural scrutiny of mutual registered agreement.",
            "Legal & Structural Wing of Sanctioning Authority",
            "G.O.Ms.No.168/2012 Rule 13(c)(v), Page 19",
            "Shared multi-owner continuous basement proposed",
            "GO_168_2012",
        )

    # =========================================================================
    # MODULE 3: SITE PROHIBITIONS — WATER BODIES, G.O.111, BANJARA HILLS, DEFENSE, AVIATION, HERITAGE
    # =========================================================================
    req_water_buffer_m = 0.0
    if plot.overlaps_ftl_or_mfl_bed:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-SITE-001",
                category="Site Restrictions & Buffers (Rule 3)",
                title="Water Body Bed / FTL / MFL Encroachment Prohibition (HYDRAA / Rule 3(a))",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value="Zero construction inside FTL / MFL / Shikam / Nala Bed",
                proposed_value="Plot/Footprint overlaps FTL/MFL bed",
                explanation="Rule 3(a)(i), NGT 2021 orders, and HYDRAA (G.O.99/2024) enforce an absolute ban on building inside any water body bed, FTL, or MFL.",
                remediation="Exclude FTL/MFL land completely (eligible for 200% TDR surrender in notified CURE projects under G.O.Ms.No.16/2026) and build outside buffer.",
                citation="G.O.Ms.No.168/2012 Rule 3(a)(i) Page 4 & G.O.Ms.No.16/2026 Page 1",
                page_ref="Page 4",
                official_url=OFFICIAL_GO_URLS["GO_16_2026"],
            )
        )

    if plot.abuts_water_body or plot.water_body_type != "NONE":
        lake_10_buf, c_l10 = gaz_val("lake_10ha_plus_buffer_m", 30.0)
        lake_sm_buf, c_lsm = gaz_val("lake_below_10ha_buffer_m", 9.0)
        wb_map = {
            "RIVER": 50.0 if (in_cure or plot.in_hmda_region) else 100.0,
            "LAKE_10HA_PLUS": lake_10_buf,
            "LAKE_BELOW_10HA": lake_sm_buf,
            "NALA_GT_10M": 9.0,
            "NALA_LE_10M": 2.0,
        }
        wb_card = c_lsm if plot.water_body_type == "LAKE_BELOW_10HA" else (c_l10 if plot.water_body_type == "LAKE_10HA_PLUS" else None)
        req_water_buffer_m = wb_map.get(plot.water_body_type, 9.0)
        if plot.water_body_preliminary_disputed:
            add_escalation(
                "ESC-02",
                "Preliminary / Disputed Water Body FTL Boundary Within 200m",
                "Adjacent kunta/lake has preliminary FTL differing across Revenue village map and Irrigation survey; final FTL boundary not yet gazetted.",
                "Executive Engineer (Irrigation) + Additional Collector (Revenue) / HYDRAA",
                "G.O.Ms.No.168/2012 Rule 3(a) & G.O.Ms.No.16/2026 Clause (ix)",
                f"Water body: {plot.water_body_type} (Preliminary FTL disputed)",
                "GO_16_2026",
            )
        if plot.water_buffer_provided_m + 1e-6 < req_water_buffer_m:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-SITE-002",
                        category="Site Restrictions & Buffers (Rule 3)",
                        title=f"Mandatory No-Build Water Body Buffer ({plot.water_body_type})",
                        status="HARD_REJECT",
                        severity="CRITICAL",
                        required_value=f">= {req_water_buffer_m:.1f} m recreational green buffer from FTL/boundary",
                        proposed_value=f"{plot.water_buffer_provided_m:.1f} m buffer provided",
                        explanation=f"Mandatory no-construction green buffer from {plot.water_body_type} is {req_water_buffer_m:.1f}m.",
                        remediation=f"Shift building envelope outside the {req_water_buffer_m:.1f}m water-body buffer zone.",
                        citation="G.O.Ms.No.168/2012 Rule 3(a)(ii) Page 4 & G.O.Ms.No.7/2016 Amend-1 Page 2",
                        official_url=OFFICIAL_GO_URLS["GO_7_2016"],
                    ),
                    wb_card,
                )
            )
        if bldg.surrenders_bulk_lake_land_gt_1_acre:
            add_escalation(
                "ESC-08",
                "Bulk Water-Body FTL/Buffer Land Surrender > 1.0 Acre for TDR",
                "G.O.Ms.No.16/2026 Clause (xi) Page 3 mandates prior approval of the State Government before issuing TDR for bulk water-body lands > 1 Acre.",
                "Special Chief Secretary, MA&UD Department",
                "G.O.Ms.No.16 dt 16-01-2026 Clause (xi), Page 3",
                "Bulk lake/buffer surrender > 1.0 Acre",
                "GO_16_2026",
            )

    # G.O.Ms.No.111 Bio-Conservation Catchment (84 Villages)
    if in_go111:
        proposed_fsi = bldg.total_habitable_bua_sqm / max(effective_gross_plot_sqm, 1.0)
        open_space_pct = 100.0 - ground_cov_pct
        prohibited_go111 = (
            bldg.occupancy_category in ("HOTEL_HOSPITALITY", "STANDALONE_INDUSTRY", "FLATTED_INDUSTRY", "RETAIL_SHOPPING_MALL", "MULTIPLEX_COMPLEX", "COMMERCIAL_OFFICE", "IT_ITES_COMPLEX")
            or bldg.total_physical_height_m >= 21.0
        )
        if prohibited_go111:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-010",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="G.O.Ms.No.111 Osmansagar & Himayatsagar 10km Catchment Prohibition",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Low-density Permitted Residential only (FSI <= 0.50, >= 60% open space, Non-High-Rise)",
                    proposed_value=f"{bldg.occupancy_category}, Height {bldg.total_physical_height_m:.1f}m, FSI {proposed_fsi:.2f}",
                    explanation=(
                        f"Village '{plot.revenue_village}' falls inside the 84-village G.O.Ms.No.111 (08-03-1996) Bio-Conservation Catchment "
                        f"(active in Dec 2026; Protected Zone S3 under MDP-2031). Industries, Major Hotels, Commercial Resorts/Complexes, and High-Rises are strictly prohibited."
                    ),
                    remediation="Commercial resort / hotel / high-rise permission cannot be granted inside G.O.Ms.No.111 catchment.",
                    citation="G.O.Ms.No.111/1996 Pages 1-5 & G.O.Ms.No.168/2012 Rule 3(a)(iv), Annexure-II Page 32",
                    page_ref="Pages 1-5",
                    official_url=OFFICIAL_GO_URLS["GO_111_1996"],
                )
            )
        if proposed_fsi > 0.50 or open_space_pct < 60.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-011",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="G.O.Ms.No.111 FSI <= 0.50 & 60% Minimum Open Space Limit",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Max FSI <= 0.50 (1:0.5) & Open Space >= 60%",
                    proposed_value=f"Proposed FSI = {proposed_fsi:.2f}, Open Space = {open_space_pct:.1f}%",
                    explanation="Clause 3(i)(a)&(c) of G.O.Ms.No.111/1996 restricts maximum FSI to 1:0.5 (0.50) and requires at least 60% open space in permitted residential zones.",
                    remediation=f"Reduce total built-up area to <= {0.50 * effective_gross_plot_sqm:.1f} sq.m and plinth coverage to <= 40%.",
                    citation="G.O.Ms.No.111 dt 08-03-1996 Clause 3(i), Page 2",
                    page_ref="Page 2",
                    official_url=OFFICIAL_GO_URLS["GO_111_1996"],
                )
            )

    if plot.distance_from_osmansagar_conduit_ft is not None and plot.distance_from_osmansagar_conduit_ft <= 100.0:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-SITE-012",
                category="Site Restrictions & Buffers (Rule 3)",
                title="100-ft Osmansagar-Asifnagar Raw Water Conduit Prohibition",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value="> 100 ft (30.48 m) from raw water conduit boundary",
                proposed_value=f"{plot.distance_from_osmansagar_conduit_ft:.1f} ft",
                explanation="No building or layout permission is allowed within 100 ft of the Osmansagar-Asifnagar conduit boundary.",
                citation="G.O.Ms.No.111/1996 Clause 3(ii), Page 2",
                official_url=OFFICIAL_GO_URLS["GO_111_1996"],
            )
        )

    # Banjara Hills & Jubilee Hills Special Regulations (Rule 3(j) + G.O.7/2016 + G.O.14/2022)
    permissible_special_height_cap_m: Optional[float] = None
    in_bj_hills = plot.in_banjara_or_jubilee_hills_ward8 or locality_low in ("banjara hills", "jubilee hills")
    if in_bj_hills:
        acres = effective_gross_plot_sqm / 4046.856
        subz = plot.banjara_jubilee_subzone
        if acres >= 7.5:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-020",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="Banjara/Jubilee Hills >= 7.5 Acre Height Cap Exemption (G.O.Ms.No.14/2022)",
                    status="CONFLICT_RESOLVED",
                    severity="INFO",
                    required_value="Site >= 7.5 Acres (30,351 sq.m) exempt from 15m cap",
                    proposed_value=f"{acres:.2f} Acres ({effective_gross_plot_sqm:.0f} sq.m), Height {bldg.total_physical_height_m:.1f}m",
                    explanation="G.O.Ms.No.14 (24-01-2022) dispensed with the Banjara/Jubilee Hills 15m height cap for sites >= 7.5 Acres subject to Table-IV, Fire & AAI NOC.",
                    citation="G.O.Ms.No.14 dt 24-01-2022 (Rule 3(j)(vii)), Page 1",
                    official_url=OFFICIAL_GO_URLS["GO_14_2022"],
                    conflict_id="CONF-10",
                )
            )
        elif subz == "ABUTTING_KBR_PARK_ROAD" and plot.will_surrender_road_widening_free:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-021",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="KBR Park Necklace Road Height Cap Exemption (G.O.Ms.No.7/2016)",
                    status="CONFLICT_RESOLVED",
                    severity="INFO",
                    required_value="Abutting road around KBR Park with free SRDP road-widening surrender",
                    proposed_value=f"Height {bldg.total_physical_height_m:.1f}m on KBR Park abutting road",
                    explanation="G.O.Ms.No.7/2016 Amendment-5 removed the 15m cap for sites abutting the road around KBR National Park upon free SRDP surrender.",
                    citation="G.O.Ms.No.7/2016 Amendment-5, Pages 2-3",
                    official_url=OFFICIAL_GO_URLS["GO_7_2016"],
                    conflict_id="CONF-10",
                )
            )
        elif subz == "JUBILEE_HILLS_CHBS_OR_PRASHASAN_NAGAR":
            permissible_special_height_cap_m = 10.0
            far_val = bldg.total_habitable_bua_sqm / max(net_plot_sqm, 1.0)
            if bldg.height_excl_stilt_or_podium_m > 10.0 or far_val > 1.0:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-SITE-022",
                        category="Site Restrictions & Buffers (Rule 3)",
                        title="Jubilee Hills CHBS / Prashasan Nagar 10m Height & 1:1 FAR Cap",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value="Height <= 10.0 m (excl. stilt) & FAR <= 1.00",
                        proposed_value=f"Height {bldg.height_excl_stilt_or_podium_m:.1f} m (excl. stilt) & FAR {far_val:.2f}",
                        explanation="Rule 3(j)(iii) caps buildings in Jubilee Hills Co-op House Building Society & Prashasan Nagar at 10.0m (excl. stilt) and max FAR 1:1.",
                        remediation="Reduce height excluding stilt to <= 10.0m and habitable BUA within FAR 1.0.",
                        citation="G.O.Ms.No.168/2012 Rule 3(j)(iii), Page 7",
                        page_ref="Page 7",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )
        elif subz == "BANJARA_RD_1_2_3_OR_JUBILEE_RD_36" and plot.will_surrender_road_widening_free and plot.road_widening_surrender_sqm > 0:
            permissible_special_height_cap_m = 30.0
            if bldg.total_physical_height_m > 30.0:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-SITE-023",
                        category="Site Restrictions & Buffers (Rule 3)",
                        title="Banjara Hills Rd 1/2/3 & Jubilee Hills Rd 36 Height Cap (30.0m)",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value="<= 30.0 m (with free road-widening surrender)",
                        proposed_value=f"{bldg.total_physical_height_m:.1f} m",
                        explanation="Maximum height on Banjara Hills Roads 1, 2, 3 & Jubilee Hills Road 36 with free road-widening surrender is 30.0m.",
                        remediation="Reduce total building height to <= 30.0m.",
                        citation="G.O.Ms.No.168/2012 Rule 3(j)(iv), Page 7",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )
        else:
            # General Ward 8 Blocks 1, 2, 3(part): Table-I 15.0m INCLUDING stilt (10.0m if road < 12m)!
            bj_cap = 10.0 if effective_road_m < 12.0 else 15.0
            permissible_special_height_cap_m = bj_cap
            # Subtle statutory trap: Table-I explicitly counts height INCLUDING stilt for Res/Apartments and 15m total for Commercial!
            checked_bj_ht = bldg.total_physical_height_m
            if checked_bj_ht > bj_cap:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-SITE-024",
                        category="Site Restrictions & Buffers (Rule 3)",
                        title="Banjara Hills & Jubilee Hills Special Height Cap (Rule 3(j) Table-I)",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value=f"<= {bj_cap:.1f} m (INCLUDING Stilt Floor per Table-I!)",
                        proposed_value=f"{checked_bj_ht:.2f} m total height ({bldg.height_excl_stilt_or_podium_m:.2f} m excl. stilt)",
                        explanation=(
                            f"Under Rule 3(j) Table-I (G.O.Ms.No.168/2012 Page 7), buildings in Banjara Hills / Jubilee Hills Ward 8 Blocks 1, 2, 3(part) "
                            f"are strictly capped at {bj_cap:.1f}m INCLUDING Stilt Floor (unless site >= 7.5 Acres under G.O.14/2022, abutting KBR Park road under G.O.7/2016, "
                            f"or on Roads 1, 2, 3 & 36 with free road-widening surrender)."
                        ),
                        remediation=f"Reduce total height including stilt to <= {bj_cap:.1f}m.",
                        citation="G.O.Ms.No.168/2012 Rule 3(j) Table-I Page 7, G.O.7/2016 & G.O.14/2022",
                        page_ref="Page 7",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                        conflict_id="CONF-10",
                        amendment_timeline=[
                            AmendmentStep(
                                year_or_date="07-04-2012",
                                document_title="G.O.Ms.No.168/2012 Rule 3(j) Table-I",
                                rule_summary="15.0m cap (including stilt) across Banjara/Jubilee Hills; 10m if road <12m or JH-CHBS; 30m on Rd 1,2,3 & 36.",
                                status="ACTIVE_WINNER",
                                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                            ),
                            AmendmentStep(
                                year_or_date="05-01-2016 & 24-01-2022",
                                document_title="G.O.Ms.No.7/2016 & G.O.Ms.No.14/2022",
                                rule_summary="Exempted only KBR Park road sites (with SRDP surrender) and mega-sites >= 7.5 Acres (30,351 sq.m). Plot is < 7.5 Acres, so 15m cap remains binding.",
                                status="ACTIVE_WINNER",
                                official_url=OFFICIAL_GO_URLS["GO_14_2022"],
                            ),
                        ],
                    )
                )

    # RCI-DRDL 120m Link Road & 1500m Missile Corridor (G.O.Ms.No.393/2013)
    if plot.in_rci_drdl_120m_link_road_row:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-SITE-040A",
                category="Site Restrictions & Buffers (Rule 3)",
                title="RCI-DRDL 120m Link Road Right-of-Way Construction Ban",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value="Zero construction inside 120m RCI-DRDL Link Road RoW",
                proposed_value="Site inside 120m RoW",
                explanation="G.O.Ms.No.393/2013 prohibits any private construction inside the 120m RCI-DRDL Link Road RoW.",
                citation="G.O.Ms.No.393 dt 14-08-2013, Page 2",
                official_url=OFFICIAL_GO_URLS["GO_393_2013"],
            )
        )
    elif in_rci_drdl:
        permissible_special_height_cap_m = min(permissible_special_height_cap_m or 999.0, 6.0)
        is_res_only = bldg.occupancy_category in ("INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT")
        total_flrs_check = bldg.above_ground_habitable_floors + (1 if bldg.has_stilt_floor else 0)
        if not is_res_only or total_flrs_check > 2 or bldg.total_physical_height_m > 6.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-040",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="RCI-DRDL 1500m Defense Missile Zone Restriction (Max G+1 <= 6.0m Residential)",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Strictly Residential Ground + 1 Floor (<= 6.0 m total height)",
                    proposed_value=f"{bldg.occupancy_category}, {total_flrs_check} floors, {bldg.total_physical_height_m:.1f} m height",
                    explanation=(
                        f"Plot in '{plot.revenue_village}' lies within the 1500m RCI-DRDL Restricted Development Zone "
                        f"notified across 12 villages under G.O.Ms.No.393 dt 14-08-2013 (Page 3). ONLY Residential G+1 buildings not exceeding 6.0m height are permitted."
                    ),
                    remediation="Restrict proposal to Residential Ground + 1 Floor with total height <= 6.0m.",
                    citation="G.O.Ms.No.393, MA&UD dt 14-08-2013, Pages 2-4",
                    page_ref="Page 3",
                    official_url=OFFICIAL_GO_URLS["GO_393_2013"],
                )
            )

    # Aviation: Hakimpet IAF Air Funnel (G.O.336/1995), RGIA 1km & AAI CCZM
    if in_hakimpet:
        dist_km = plot.hakimpet_funnel_distance_km if plot.hakimpet_funnel_distance_km is not None else 2.0
        iaf_cap = 7.0 if dist_km <= 1.0 else 15.0
        permissible_special_height_cap_m = min(permissible_special_height_cap_m or 999.0, iaf_cap)
        if bldg.total_physical_height_m > iaf_cap:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-032",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="Hakimpet Air Force Station Air Funnel Height Cap (G.O.Ms.No.336/1995)",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value=f"<= {iaf_cap:.1f} m ({'0-1 km' if dist_km <= 1.0 else '1-4 km'} funnel zone) + IAF NOC",
                    proposed_value=f"{bldg.total_physical_height_m:.1f} m at {dist_km:.1f} km",
                    explanation=f"G.O.Ms.No.336/1995 caps height in Hakimpet IAF Air Funnel at {iaf_cap:.1f}m.",
                    remediation=f"Limit height to <= {iaf_cap:.1f}m and obtain Indian Air Force NOC.",
                    citation="G.O.Ms.No.336 dt 25-07-1995, Pages 1 & 3",
                    official_url=OFFICIAL_GO_URLS["GO_336_1995"],
                )
            )

    if plot.distance_from_rgia_airport_m is not None and plot.distance_from_rgia_airport_m <= 1000.0 and bldg.total_physical_height_m >= 21.0:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-SITE-030",
                category="Site Restrictions & Buffers (Rule 3)",
                title="1 km RGIA Shamshabad Airport Perimeter High-Rise Ban",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value="< 21.0 m (High-Rise prohibited within 1 km of RGIA boundary)",
                proposed_value=f"{bldg.total_physical_height_m:.1f} m at {plot.distance_from_rgia_airport_m:.0f} m",
                explanation="Annexure-II of G.O.Ms.No.168/2012 prohibits High-Rise buildings within 1 km of Shamshabad International Airport boundary.",
                citation="G.O.Ms.No.168/2012 Annexure-II, Page 32",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    top_amsl = plot.site_ground_elevation_amsl_m + bldg.total_physical_height_m
    if (plot.in_aai_cczm_zone or bldg.total_physical_height_m > 18.0) and top_amsl > plot.cczm_permissible_top_amsl_m:
        if "AAI_HEIGHT_NOC" not in uploaded_set:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-033",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="AAI Colour Coded Zoning Map (CCZM) Elevation Exceeded Without AAI NOC",
                    status="MISSING_DOCUMENT",
                    severity="CRITICAL",
                    required_value=f"Top AMSL <= {plot.cczm_permissible_top_amsl_m:.1f}m OR Specific AAI NOC",
                    proposed_value=f"Top AMSL = {top_amsl:.1f}m (AAI NOC missing)",
                    explanation="Building top elevation exceeds AAI CCZM auto-clearance ceiling; prior AAI NOC is mandatory.",
                    remediation="Obtain Airports Authority of India (AAI) NOC on NOCAS portal.",
                    citation="G.O.Ms.No.168/2012 Rule 3(d)(i), Page 5",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

    # Defense Proximity (500m-1000m -> ESC-18)
    if plot.distance_from_defense_boundary_m is not None and plot.distance_from_defense_boundary_m <= 1000.0:
        if bldg.total_physical_height_m >= 21.0 or plot.distance_from_defense_boundary_m <= 500.0:
            add_escalation(
                "ESC-18",
                "Defense Establishment Proximity & Works of Defence Act Verification",
                "G.O.7/2016 waived routine ULB insistence on Defense NOC, while Works of Defence Act 1903 notifications & Annexure-II (1 km High-Rise ban) require facility-specific verification.",
                "Local Military Authority (LMA) & Town Planning Legal Cell",
                "G.O.Ms.No.168/2012 Rule 3(f), Annexure-II p. 32 & G.O.7/2016 Amend-4",
                f"Distance to Defense boundary: {plot.distance_from_defense_boundary_m:.0f} m, Height: {bldg.total_physical_height_m:.1f} m",
                "GO_7_2016",
            )

    # ASI Protected Monument (100m ban / 100-200m NMA NOC) & Religious Structures (100m / 300m)
    if plot.distance_from_asi_monument_m is not None:
        if plot.distance_from_asi_monument_m <= 100.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-053A",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="ASI Protected Monument 100m Prohibited Zone",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="> 100.0 m from ASI Protected Monument boundary",
                    proposed_value=f"{plot.distance_from_asi_monument_m:.1f} m",
                    explanation="Zero construction is permitted within 100m Prohibited Area of an ASI Protected Monument (AMASR Act & Rule 3(h)(i)).",
                    citation="G.O.Ms.No.168/2012 Rule 3(h)(i), Page 6",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )
        elif plot.distance_from_asi_monument_m <= 200.0 and "NMA_MONUMENT_NOC" not in uploaded_set:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-053B",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="ASI Regulated Area (100m-200m) National Monuments Authority (NMA) NOC",
                    status="MISSING_DOCUMENT",
                    severity="CRITICAL",
                    required_value="Prior NMA NOC mandatory for 100m-200m Regulated Area",
                    proposed_value=f"{plot.distance_from_asi_monument_m:.1f} m (NMA NOC not uploaded)",
                    explanation="Construction between 100m and 200m of an ASI Monument requires prior National Monuments Authority clearance.",
                    remediation="Obtain and upload NMA NOC.",
                    citation="G.O.Ms.No.168/2012 Rule 3(h)(ii), Page 6",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

    if plot.distance_from_notified_religious_m is not None:
        if plot.distance_from_notified_religious_m <= 100.0 and bldg.total_physical_height_m > 10.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-055A",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="100m Radius of Notified Religious Structure (10.0m Height Cap)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="<= 10.0 m height within 100m radius",
                    proposed_value=f"{bldg.total_physical_height_m:.1f} m at {plot.distance_from_notified_religious_m:.0f} m",
                    explanation="Rule 3(i) caps building height at 10.0m within 100m of notified religious structures (Annexure-VII).",
                    citation="G.O.Ms.No.168/2012 Rule 3(i) Page 6 & Annexure-VII Page 324",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )
        elif 100.0 < plot.distance_from_notified_religious_m <= 300.0 and bldg.total_physical_height_m >= 21.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SITE-055B",
                    category="Site Restrictions & Buffers (Rule 3)",
                    title="100m-300m Radius of Notified Religious Structure (Non-High-Rise Only)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="< 21.0 m (Non-High-Rise only within 100-300m)",
                    proposed_value=f"{bldg.total_physical_height_m:.1f} m",
                    explanation="Rule 3(i) prohibits High-Rise structures within 100m-300m of notified religious structures.",
                    citation="G.O.Ms.No.168/2012 Rule 3(i), Page 6",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

    if plot.has_ht_line_crossing and plot.ht_clearance_m < 3.0:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-SITE-051",
                category="Site Restrictions & Buffers (Rule 3)",
                title="High Tension (HT) Power Line Minimum 3.0m Clearance",
                status="VIOLATION",
                severity="CRITICAL",
                required_value=">= 3.0 m horizontal & vertical clearance",
                proposed_value=f"{plot.ht_clearance_m:.2f} m clearance",
                explanation="Rule 3(c) requires at least 3.0m clearance from High Tension electrical lines (1.5m for LT lines).",
                citation="G.O.Ms.No.168/2012 Rule 3(c), Pages 4-5",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    if plot.near_oil_or_gas_pipeline:
        add_escalation(
            "ESC-19",
            "Cross-Country Oil / Gas Pipeline Right-of-Way Clearance",
            "Rule 3(g) delegates stretch-specific safety offset distances and NOC verification to the concerned Oil/Gas Pipeline PSU.",
            "Concerned Oil / Gas Pipeline Authority & Town Planning Wing",
            "G.O.Ms.No.168/2012 Rule 3(g), Page 6",
            "Plot adjacent to Oil/Gas pipeline corridor",
            "GO_168_2012",
        )

    # =========================================================================
    # MODULE 4: PLOT LAYOUT ELIGIBILITY (LRS 26-08-2020) & APPROACH ROAD (TABLE-II)
    # =========================================================================
    if xdoc.has_agreement_of_sale_or_gpa_only and not xdoc.has_registered_sale_deed:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-LRS-001",
                category="Approach Road & Layout Eligibility",
                title="Unregistered Agreement of Sale / GPA Ownership Rejection",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value="Registered Sale Deed / Title Deed",
                proposed_value="Agreement of Sale / Unregistered GPA only",
                explanation="Under G.O.Ms.No.131/2020 Rule 6(a) Page 3, Agreement of Sale or GPA is not accepted as ownership evidence.",
                remediation="Execute and upload Registered Sale / Title Deed.",
                citation="G.O.Ms.No.131/2020 Rule 6(a), Page 3",
                official_url=OFFICIAL_GO_URLS["GO_131_2020"],
            )
        )

    deed_date = xdoc.sale_deed_registration_date or plot.registered_sale_deed_date
    if plot.layout_status == "UNAPPROVED_PLOT":
        if deed_date > "2020-08-26":
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-LRS-003",
                    category="Approach Road & Layout Eligibility",
                    title="Unapproved Layout Plot Registered After 26-08-2020 Statutory Cut-Off",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Approved Layout OR LRS-Eligible Deed Registered on/before 26-08-2020",
                    proposed_value=f"Unapproved Layout; Sale Deed Registered on {deed_date} (post 26-08-2020)",
                    explanation=(
                        f"Plot lies in an unapproved layout with Sale Deed registered on {deed_date}, after the Telangana LRS statutory cut-off date "
                        f"of 26-08-2020. Under G.O.Ms.No.131/2020 Rules 2(e), 6(a) & 13(c) (Pages 2-3, 6) and BuildNow Checklist B, "
                        f"NO building permission can be granted on post-26-08-2020 unapproved plots."
                    ),
                    remediation="Apply for full HMDA Layout Approval under G.O.Ms.No.105/2021 before seeking building permission.",
                    citation="G.O.Ms.No.131, MA&UD dt 31-08-2020 Rules 2(e), 6(a) & 13(c), Pages 2-6",
                    page_ref="Pages 2-6",
                    official_url=OFFICIAL_GO_URLS["GO_131_2020"],
                )
            )
        elif not plot.has_lrs_fee_paid and "LRS_PROCEEDING" not in uploaded_set:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-LRS-004",
                    category="Approach Road & Layout Eligibility",
                    title="Pre-26-08-2020 Unapproved Plot — LRS & 14% Open Space Charges Required",
                    status="MISSING_DOCUMENT",
                    severity="HIGH",
                    required_value="LRS Regularization Proceeding OR LRS Basic + 14% Pro-Rata Open Space Fee Payment",
                    proposed_value=f"Pre-cutoff deed ({deed_date}) without LRS clearance",
                    explanation="Plots registered on/before 26-08-2020 in unapproved layouts must clear LRS regularization & 14% open space charges under G.O.131/2020.",
                    remediation="Upload LRS Proceeding or opt for LRS + 14% pro-rata open space fee compounding in BuildNow fee challan.",
                    citation="G.O.Ms.No.131/2020 Rules 10 & 12, Pages 4-6",
                    official_url=OFFICIAL_GO_URLS["GO_131_2020"],
                )
            )
    else:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-LRS-002",
                category="Approach Road & Layout Eligibility",
                title="Plot Layout & Title Eligibility Verification",
                status="PASS",
                severity="INFO",
                required_value="Approved Layout / LRS Regularized / Gramakantam",
                proposed_value=f"{plot.layout_status} (Deed dt. {deed_date})",
                explanation="Plot satisfies statutory layout eligibility under Telangana Building Rules & BuildNow Checklist B.",
                citation="G.O.Ms.No.168/2012 & BuildNow Checklist B",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    # Road Widening Free Surrender Check (Rule 16(a))
    if plot.road_widening_surrender_sqm > 0 and not plot.will_surrender_road_widening_free:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-TDR-001",
                category="Approach Road & Layout Eligibility",
                title="Master Plan Road-Widening Free Gift Deed Requirement (Rule 16(a))",
                status="HARD_REJECT",
                severity="CRITICAL",
                required_value=f"Free Registered Gift Deed surrender of {plot.road_widening_surrender_sqm:.1f} sq.m",
                proposed_value="Applicant declined free surrender of road-widening strip",
                explanation="Rule 16(a) mandates that no permission shall be granted unless road-widening affected land is surrendered free of cost.",
                remediation="Execute Registered Gift Deed for affected road strip and claim 400% TDR or setback/floor concessions.",
                citation="G.O.Ms.No.168/2012 Rule 16(a), Page 22",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    # Corner Plot Splay Check (Rule 5(f)(xiv))
    req_splay_m = 0.0
    if plot.is_corner_plot:
        if effective_road_m < 12.0:
            req_splay_m = 3.0
        elif effective_road_m <= 24.0:
            req_splay_m = 4.5
        else:
            req_splay_m = 6.0
        if plot.corner_splay_provided_m + 1e-6 < req_splay_m:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ROAD-013",
                    category="Approach Road & Layout Eligibility",
                    title="Mandatory Corner Plot Junction Splay (Rule 5(f)(xiv))",
                    status="VIOLATION",
                    severity="MEDIUM",
                    required_value=f"{req_splay_m:.1f} m x {req_splay_m:.1f} m corner splay",
                    proposed_value=f"{plot.corner_splay_provided_m:.1f} m x {plot.corner_splay_provided_m:.1f} m",
                    explanation=f"Corner plots on {effective_road_m:.1f}m roads must surrender a {req_splay_m:.1f}m x {req_splay_m:.1f}m junction splay.",
                    remediation=f"Demarcate {req_splay_m:.1f}m x {req_splay_m:.1f}m corner splay in Site Plan.",
                    citation="G.O.Ms.No.168/2012 Rule 5(f)(xiv), Page 11",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

    # =========================================================================
    # MODULE 5: HIGH-RISE (>=21m G.O.95/2026) vs NON-HIGH-RISE (<21m) SETBACKS & PODIUM
    # =========================================================================
    hr_thresh_m, c_hr_ht = gaz_val("high_rise_min_height_m", 21.0)
    is_high_rise = bldg.total_physical_height_m >= hr_thresh_m
    is_comm_like = bldg.occupancy_category in (
        "COMMERCIAL_OFFICE",
        "RETAIL_SHOPPING_MALL",
        "HOTEL_HOSPITALITY",
        "IT_ITES_COMPLEX",
        "MULTIPLEX_COMPLEX",
        "MIXED_USE",
    )
    is_ind_like = bldg.occupancy_category in ("STANDALONE_INDUSTRY", "FLATTED_INDUSTRY")

    # Check CONF-01: 18m-21m Band under G.O.Ms.No.95/2026!
    if 18.0 < bldg.total_physical_height_m < 21.0:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-HR-001A",
                category="Height, Setbacks & Envelope",
                title="2026 High-Rise Threshold Revision (18m -> 21.0m per G.O.Ms.No.95/2026)",
                status="CONFLICT_RESOLVED",
                severity="INFO",
                required_value="High-Rise begins at 21.0 m (was 18.0 m in 2012 G.O.168)",
                proposed_value=f"{bldg.total_physical_height_m:.2f} m total height -> Classified as Non-High-Rise",
                explanation="G.O.Ms.No.95 (21-03-2026) Clause 5(i) raised the High-Rise Building threshold in Rule 2(f) from 18.0m to 21.0m.",
                citation="G.O.Ms.No.95 dt 21-03-2026 Clause 5(i), Page 1",
                page_ref="Page 1",
                official_url=OFFICIAL_GO_URLS["GO_95_2026"],
                conflict_id="CONF-01",
                amendment_timeline=[
                    AmendmentStep(
                        year_or_date="07-04-2012",
                        document_title="G.O.Ms.No.168/2012 Rule 2(f)",
                        rule_summary="High-Rise defined as 18m or more in height.",
                        status="SUPERSEDED",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    ),
                    AmendmentStep(
                        year_or_date="21-03-2026",
                        document_title="G.O.Ms.No.95/2026 Clause 5(i)",
                        rule_summary="Substituted Rule 2(f): High-Rise defined as 21.0m or more (750-2000 sq.m plots allowed 18-21m via TDR).",
                        status="ACTIVE_WINNER",
                        official_url=OFFICIAL_GO_URLS["GO_95_2026"],
                    ),
                ],
            )
        )

    if 750.0 <= net_plot_sqm < 2000.0 and 18.0 < bldg.height_excl_stilt_or_podium_m <= 21.0 and not bldg.uses_tdr:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-TDR-021",
                category="Height, Setbacks & Envelope",
                title="750-2000 sq.m Plot Building 18m-21m Without Mandatory TDR",
                status="VIOLATION",
                severity="HIGH",
                required_value="TDR Utilization mandatory for 18m-21m height on 750-2000 sq.m plots",
                proposed_value=f"Net Plot {net_plot_sqm:.0f} sq.m, Height {bldg.height_excl_stilt_or_podium_m:.1f}m, TDR = False",
                explanation="Under G.O.Ms.No.95/2026 Clause 5(ii) (Rule 17(d)(viii)), plots of 750-2000 sq.m are permitted 18m-21m height ONLY through utilization of TDR.",
                remediation="Load equivalent TDR certificate for the 18m-21m BUA increment or cap height at 18.0m.",
                citation="G.O.Ms.No.95 dt 21-03-2026 Clause 5(ii), Page 1",
                official_url=OFFICIAL_GO_URLS["GO_95_2026"],
            )
        )

    # Setbacks & Table-II / Table-III / Table-IV Computation
    req_front_m = 3.0
    req_rear_m = 3.0
    req_side_m = 3.0
    req_min_road_m = 9.0
    setback_table_label = ""
    effective_ht_for_table = bldg.height_excl_stilt_or_podium_m
    setback_gaz_card: Optional[dict] = None

    if is_high_rise:
        # Minimum Plot Area for High-Rise (2000 sq.m baseline, or Gazette amended)
        hr_plot_std, c_hr_plot = gaz_val("high_rise_min_plot_sqm", 2000.0)
        min_hr_plot = (hr_plot_std * 0.90) if (effective_gross_plot_sqm >= hr_plot_std and plot.road_widening_surrender_sqm > 0) else hr_plot_std
        if net_plot_sqm + 1e-6 < min_hr_plot:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-HR-002",
                        category="Height, Setbacks & Envelope",
                        title=f"Minimum Plot Area for High-Rise Building (>= {hr_thresh_m:.1f}m)",
                        status="HARD_REJECT",
                        severity="CRITICAL",
                        required_value=f">= {min_hr_plot:.0f} sq.m net plot area ({hr_plot_std:.0f} sq.m standard)",
                        proposed_value=f"{net_plot_sqm:.1f} sq.m net plot area",
                        explanation=f"High-Rise buildings (>={hr_thresh_m:.1f}m) are prohibited on plots smaller than {hr_plot_std:.0f} sq.m.",
                        remediation=f"Reduce total height below {hr_thresh_m:.1f}m.",
                        citation="G.O.Ms.No.168/2012 Rule 7(a)(ii)-(iii) Page 12 & G.O.Ms.No.95/2026 Page 1",
                        official_url=OFFICIAL_GO_URLS["GO_95_2026"],
                    ),
                    c_hr_plot or c_hr_ht,
                )
            )

        if (plot.in_annexure_i_congested_area or plot.in_annexure_ii_prohibited_highrise) and not (
            plot.in_erstwhile_mch_core and effective_road_m >= 30.0
        ):
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-HR-003",
                    category="Height, Setbacks & Envelope",
                    title="Annexure-I / Annexure-II Prohibited High-Rise Locality",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Non-High-Rise (< 21.0 m) in Annexure-I/II congested zone",
                    proposed_value=f"High-Rise {bldg.total_physical_height_m:.1f} m",
                    explanation="High-Rise buildings are prohibited in Annexure-I & II areas (unless abutting >=30m road in erstwhile MCH area).",
                    citation="G.O.Ms.No.168/2012 Rule 7(a)(i) & Annexure-II, Pages 12 & 31-32",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

        # Above-Ground Parking / Stilt / Podium Height Exclusion for Table-IV Setback Lookup!
        if bldg.total_physical_height_m > effective_ht_for_table + 0.1:
            old_slab = _lookup_table_iv_slab(bldg.total_physical_height_m)
            new_slab = _lookup_table_iv_slab(effective_ht_for_table)
            if new_slab["setback_m"] < old_slab["setback_m"]:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-HR-001B",
                        category="Height, Setbacks & Envelope",
                        title="Above-Ground Parking / Podium Height Excluded for Table-IV Setbacks",
                        status="CONFLICT_RESOLVED",
                        severity="INFO",
                        required_value=f"Table-IV at {effective_ht_for_table:.1f}m excl. parking = {new_slab['setback_m']:.1f}m (vs {old_slab['setback_m']:.1f}m on {bldg.total_physical_height_m:.1f}m total)",
                        proposed_value=f"Total {bldg.total_physical_height_m:.1f}m -> Effective Table-IV height {effective_ht_for_table:.1f}m",
                        explanation=(
                            f"Under G.O.Ms.No.7/2016 Amendment-9 (Rule 7(a)(xvi)) & G.O.Ms.No.103/2021 Rule 7(b)(iv), "
                            f"above-ground stilt/podium parking height is excluded when looking up Table-IV setbacks, reducing required setback "
                            f"from {old_slab['setback_m']:.1f}m to {new_slab['setback_m']:.1f}m."
                        ),
                        citation="G.O.Ms.No.7/2016 Amendment-9 Page 3 & G.O.Ms.No.103/2021 Page 1",
                        official_url=OFFICIAL_GO_URLS["GO_7_2016"],
                        conflict_id="CONF-01",
                    )
                )

        slab = _lookup_table_iv_slab(effective_ht_for_table)
        req_min_road_m = slab["min_road_m"]
        base_hr_sb = slab["setback_m"]
        if bldg.uses_tdr and bldg.uses_tdr_10pct_setback_relaxation:
            base_hr_sb = slab["min_after_10pct_tdr_m"]
        bline = _lookup_table_iii_building_line(net_plot_sqm, effective_road_m, is_comm_like or is_ind_like)
        req_front_m = max(base_hr_sb, bline)
        req_rear_m = base_hr_sb
        req_side_m = base_hr_sb
        setback_table_label = f"Table-IV High-Rise (G.O.50/2019 + G.O.65/2019 + G.O.95/2026) @ {effective_ht_for_table:.1f}m"

        # CONF-06: Building Length > 40m Penalty Deleted by G.O.Ms.No.65/2019 & >55m Cap!
        if bldg.building_length_m > 40.0 or effective_ht_for_table > 55.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-HR-010A",
                    category="Height, Setbacks & Envelope",
                    title="Table-IV >55m Cap & Deletion of >40m Building Length +10% Setback Penalty",
                    status="CONFLICT_RESOLVED",
                    severity="INFO",
                    required_value=f"{base_hr_sb:.1f} m all-round setback (Zero +10% penalty for {bldg.building_length_m:.0f}m length)",
                    proposed_value=f"Length {bldg.building_length_m:.1f}m, Tower Height {effective_ht_for_table:.1f}m",
                    explanation=(
                        f"G.O.Ms.No.50 (22-04-2019) capped Table-IV >55m setbacks (17m/18m/20m) but added a +10% penalty footnote for buildings >40m long. "
                        f"Just 39 days later, G.O.Ms.No.65 (31-05-2019) deleted that footnote, saving {(base_hr_sb * 0.10):.2f}m on each side."
                    ),
                    citation="G.O.Ms.No.50/2019 Page 2 & G.O.Ms.No.65 dt 31-05-2019 Page 1",
                    official_url=OFFICIAL_GO_URLS["GO_65_2019"],
                    conflict_id="CONF-06",
                    amendment_timeline=[
                        AmendmentStep(
                            year_or_date="07-04-2012",
                            document_title="G.O.Ms.No.168/2012 Table-IV",
                            rule_summary="Uncapped +0.5m per 5m height above 55m.",
                            status="SUPERSEDED",
                            official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                        ),
                        AmendmentStep(
                            year_or_date="22-04-2019",
                            document_title="G.O.Ms.No.50/2019 Table-IV Footnote 2",
                            rule_summary="Capped 55-70m at 17m, 70-120m at 18m, >120m at 20m, BUT added +10% setback penalty if length/depth >40m.",
                            status="SUPERSEDED",
                            official_url=OFFICIAL_GO_URLS["GO_50_2019"],
                        ),
                        AmendmentStep(
                            year_or_date="31-05-2019",
                            document_title="G.O.Ms.No.65/2019",
                            rule_summary="Deleted Footnote 2 (>40m length penalty) while preserving 17m/18m/20m caps.",
                            status="ACTIVE_WINNER",
                            official_url=OFFICIAL_GO_URLS["GO_65_2019"],
                        ),
                    ],
                )
            )

        # 7m Service Road on >=30m Roads (Rule 7(a)(ix))
        if effective_road_m >= 30.0 and not plot.provides_7m_service_road:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-HR-014",
                    category="Height, Setbacks & Envelope",
                    title="7.0m 2-Lane Black-Topped Service Road on >= 30m Approach Road",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="7.0 m 2-lane BT service road (or cost deposit with authority)",
                    proposed_value="No 7m service road provision demarcated",
                    explanation="Rule 7(a)(ix) mandates a 7.0m wide 2-lane black-topped service road for High-Rise sites abutting >=30m roads.",
                    remediation="Demarcate 7.0m service road within RoW or opt for laying-cost deposit.",
                    citation="G.O.Ms.No.168/2012 Rule 7(a)(ix), Page 13",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

        # Podium Parking Checks (G.O.103/2021 + Memo 15579/2022)
        if bldg.has_podium_parking:
            req_pod_sb = 9.0 if effective_ht_for_table > 55.0 else 7.0
            req_turn_rad = 14.0 if effective_ht_for_table > 55.0 else 12.0
            max_pod_basements = 3 if (is_comm_like or is_ind_like) else 2

            if bldg.podium_height_m > 15.0:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-POD-001",
                        category="Podium & Special Typologies",
                        title="Podium Parking Maximum Height Cap (15.0m)",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value="<= 15.0 m podium height",
                        proposed_value=f"{bldg.podium_height_m:.1f} m",
                        explanation="Rule 7(b)(i) of G.O.Ms.No.103/2021 caps Podium height at 15.0m.",
                        citation="G.O.Ms.No.103 dt 03-07-2021, Page 1",
                        official_url=OFFICIAL_GO_URLS["GO_103_2021"],
                    )
                )
            if (effective_gross_plot_sqm / 4046.856) > 10.0 and bldg.num_podium_blocks < 2:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-POD-002",
                        category="Podium & Special Typologies",
                        title="Sites > 10 Acres Multi-Podium Separation Requirement",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=">= 2 separate podium blocks on sites > 10 Acres",
                        proposed_value=f"{bldg.num_podium_blocks} continuous podium",
                        explanation="Rule 7(b)(iii) prohibits a single continuous podium on sites exceeding 10 Acres.",
                        citation="G.O.Ms.No.103/2021, Page 1",
                        official_url=OFFICIAL_GO_URLS["GO_103_2021"],
                    )
                )
            if bldg.podium_setback_all_round_m + 1e-6 < req_pod_sb or bldg.fire_turning_radius_m + 1e-6 < req_turn_rad:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-POD-003",
                        category="Podium & Special Typologies",
                        title="Podium Setback & Fire Tender Turning Radius",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value=f"Podium Setback >= {req_pod_sb:.1f} m & Turning Radius >= {req_turn_rad:.1f} m",
                        proposed_value=f"Podium Setback {bldg.podium_setback_all_round_m:.1f} m & Turning Radius {bldg.fire_turning_radius_m:.1f} m",
                        explanation="G.O.Ms.No.103/2021 mandates 7m podium setback (12m radius) up to 55m tower height and 9m podium setback (14m radius) above 55m, with zero relaxation.",
                        citation="G.O.Ms.No.103/2021 Page 1 & Memo 15579/2022",
                        official_url=OFFICIAL_GO_URLS["GO_103_2021"],
                    )
                )

            # CONF-07: Memo 15579/2022 3.0m Tower Step-Back (or Gazette amended!)
            req_tower_step_m, c_pod_step = gaz_val("podium_tower_stepback_min_m", 3.0)
            if bldg.tower_stepback_from_podium_edge_m + 1e-6 >= req_tower_step_m:
                add_finding(
                    apply_gazette_card(
                        RuleFinding(
                            rule_id="LOGIC-POD-004",
                            category="Podium & Special Typologies",
                            title=f"Podium Tower-Level Step-Back ({req_tower_step_m:.1f}m per Memo 15579/2022)",
                            status="CONFLICT_RESOLVED",
                            severity="INFO",
                            required_value=f">= {req_tower_step_m:.1f} m step-back from podium edge (+ Table-IV from plot boundary)",
                            proposed_value=f"{bldg.tower_stepback_from_podium_edge_m:.2f} m tower step-back; Total height {bldg.total_physical_height_m:.1f}m",
                            explanation=(
                                f"Resolved 3-document podium conflict: G.O.168/2012 capped podium buildings at 50m; G.O.103/2021 removed the 50m cap; "
                                f"Memo 5544 (19-04-2022) demanded 7.0m tower step-back; Memo No. 15579/Plg.III/2022 (22-12-2022) superseded Memo 5544 "
                                f"and set {req_tower_step_m:.1f}m minimum tower-level setback."
                            ),
                            citation="G.O.Ms.No.103/2021 + Memo No. 15579/Plg.III/2022 dt 22-12-2022",
                            official_url=OFFICIAL_GO_URLS["MEMO_15579_2022"],
                            conflict_id="CONF-07",
                            amendment_timeline=[
                                AmendmentStep(
                                    year_or_date="07-04-2012",
                                    document_title="G.O.Ms.No.168/2012 Rule 7(b)",
                                    rule_summary="Podium buildings capped at 50.0m total height.",
                                    status="SUPERSEDED",
                                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                                ),
                                AmendmentStep(
                                    year_or_date="19-04-2022",
                                    document_title="Memo No. 5544/Plg.III/2022",
                                    rule_summary="Required 7.0m setback at Tower level on podiums.",
                                    status="SUPERSEDED",
                                    official_url=OFFICIAL_GO_URLS["MEMO_5544_2022"],
                                ),
                                AmendmentStep(
                                    year_or_date="22-12-2022",
                                    document_title="Memo No. 15579/Plg.III/2022",
                                    rule_summary="Superseded Memo 5544; restored 3.0m minimum Tower-level setback with G.O.103/2021 uncapped tower height.",
                                    status="ACTIVE_WINNER",
                                    official_url=OFFICIAL_GO_URLS["MEMO_15579_2022"],
                                ),
                            ],
                        ),
                        c_pod_step,
                    )
                )
            else:
                add_finding(
                    apply_gazette_card(
                        RuleFinding(
                            rule_id="LOGIC-POD-004",
                            category="Podium & Special Typologies",
                            title=f"Podium Tower-Level Minimum {req_tower_step_m:.1f}m Step-Back",
                            status="VIOLATION",
                            severity="HIGH",
                            required_value=f">= {req_tower_step_m:.1f} m step-back from podium edge",
                            proposed_value=f"{bldg.tower_stepback_from_podium_edge_m:.2f} m",
                            explanation=f"Tower block must maintain at least {req_tower_step_m:.1f}m step-back from podium edge.",
                            citation="Memo No. 15579/Plg.III/2022 dt 22-12-2022",
                            official_url=OFFICIAL_GO_URLS["MEMO_15579_2022"],
                        ),
                        c_pod_step,
                    )
                )

            if bldg.num_cellars > max_pod_basements:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-POD-005",
                        category="Podium & Special Typologies",
                        title="Maximum Permissible Basements Under Podium Building",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f"<= {max_pod_basements} basements ({'Commercial' if is_comm_like else 'Residential'} with Podium)",
                        proposed_value=f"{bldg.num_cellars} basements",
                        explanation=f"G.O.Ms.No.103/2021 Rule 7(b)(vii) restricts basements under podium buildings to {max_pod_basements}.",
                        citation="G.O.Ms.No.103/2021 Rule 7(b)(vii), Page 2",
                        official_url=OFFICIAL_GO_URLS["GO_103_2021"],
                    )
                )
            if bldg.has_front_compound_wall_on_podium:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-POD-008",
                        category="Podium & Special Typologies",
                        title="Prohibition of Front Compound Wall Between Podium and Road RoW",
                        status="VIOLATION",
                        severity="MEDIUM",
                        required_value="No front compound wall between Podium & Road RoW",
                        proposed_value="Front compound wall shown in Site Plan",
                        explanation="Rule 7(b)(xiii) of G.O.Ms.No.103/2021 prohibits any compound wall between Podium and Road Right-of-Way.",
                        citation="G.O.Ms.No.103/2021 Page 2",
                        official_url=OFFICIAL_GO_URLS["GO_103_2021"],
                    )
                )
    else:
        # NON-HIGH-RISE (< 21.0m)
        use_comm_table = is_comm_like or is_ind_like
        setback_table_label = (
            "Table-III(C) Commercial (G.O.Ms.No.145/2024)"
            if is_comm_like
            else ("Table-III(A)/(B) Industrial (G.O.143/144 of 2024)" if is_ind_like else "Table-III Residential/Institutional (G.O.Ms.No.168/2012)")
        )
        nhr_row, max_bracket_ht = _lookup_non_high_rise_row(net_plot_sqm, effective_ht_for_table, use_comm_table)

        # Table-II Minimum Road Width for Non-High-Rise
        if is_ind_like:
            req_min_road_m = 9.0 if net_plot_sqm <= 1000.0 else 12.0
        elif is_comm_like:
            req_min_road_m = 9.0 if (plot.in_annexure_i_congested_area and effective_ht_for_table <= 10.0) else 12.0
        elif bldg.occupancy_category in ("RETAIL_SHOPPING_MALL", "MULTIPLEX_COMPLEX", "COLLEGE_HIGHER_ED") or bldg.hospital_beds_count > 20:
            req_min_road_m = 18.0
        elif effective_ht_for_table > 15.0 or bldg.dwelling_units_count > 100 or bldg.is_group_development_scheme:
            req_min_road_m = 12.0
        else:
            req_min_road_m = 9.0

        if nhr_row is None:
            # Check if in 18-21m band on >=750 sq.m plot
            if net_plot_sqm >= 750.0 and 18.0 < effective_ht_for_table < 21.0:
                req_front_m = max(7.0, _lookup_table_iii_building_line(net_plot_sqm, effective_road_m, use_comm_table))
                req_rear_m = 6.0 if net_plot_sqm <= 2000.0 else 7.0
                req_side_m = req_rear_m
            else:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-NHR-HT-CAP",
                        category="Height, Setbacks & Envelope",
                        title=f"Maximum Permissible Non-High-Rise Height Exceeded for {net_plot_sqm:.0f} sq.m Plot",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value=f"<= {max_bracket_ht:.1f} m (excluding stilt)",
                        proposed_value=f"{effective_ht_for_table:.2f} m (excluding stilt)",
                        explanation=f"For a net plot of {net_plot_sqm:.1f} sq.m, {setback_table_label} caps building height excluding stilt at {max_bracket_ht:.1f}m.",
                        remediation=f"Reduce height excluding stilt to <= {max_bracket_ht:.1f}m.",
                        citation=setback_table_label,
                        official_url=OFFICIAL_GO_URLS["GO_145_2024" if is_comm_like else "GO_168_2012"],
                    )
                )
                req_front_m = 3.0
                req_rear_m = 3.5
                req_side_m = 3.5
        else:
            col = _road_col_idx(effective_road_m)
            req_front_m = nhr_row["front"][col]
            req_rear_m = nhr_row["other_sides"]
            req_side_m = nhr_row["other_sides"]
            if nhr_row.get("min_road_m"):
                req_min_road_m = max(req_min_road_m, nhr_row["min_road_m"])

            if is_comm_like and net_plot_sqm <= 1000.0:
                if col == 0:
                    comm_fr_ov, c_cfr = gaz_val("comm_front_setback_up_to_12m_road_m", req_front_m)
                    if c_cfr and c_cfr.get("is_extraordinary_amendment"):
                        req_front_m = comm_fr_ov
                        setback_gaz_card = c_cfr
                if 500.0 <= net_plot_sqm <= 1000.0:
                    comm_sd_ov, c_csd = gaz_val("comm_side_setback_500_to_1000_sqm_m", req_side_m)
                    if c_csd and c_csd.get("is_extraordinary_amendment"):
                        req_side_m = comm_sd_ov
                        req_rear_m = comm_sd_ov
                        setback_gaz_card = c_csd

            # Check CONF-05: Compare Commercial Table-III(C) (G.O.145/2024) vs Old 2012 Table-III!
            if is_comm_like:
                old_res_row, _ = _lookup_non_high_rise_row(net_plot_sqm, effective_ht_for_table, False)
                if old_res_row and (req_front_m < old_res_row["front"][col] or req_side_m < old_res_row["other_sides"]):
                    add_finding(
                        RuleFinding(
                            rule_id="LOGIC-NHR-001C",
                            category="Height, Setbacks & Envelope",
                            title="Commercial Liberalized Setbacks Applied (Table-III(C) G.O.Ms.No.145/2024)",
                            status="CONFLICT_RESOLVED",
                            severity="INFO",
                            required_value=f"Front {req_front_m:.1f}m, Other Sides {req_side_m:.1f}m (was Front {old_res_row['front'][col]:.1f}m, Sides {old_res_row['other_sides']:.1f}m in 2012)",
                            proposed_value=f"Front {bldg.front_setback_m:.1f}m, Sides {min(bldg.rear_setback_m, bldg.side1_setback_m, bldg.side2_setback_m):.1f}m",
                            explanation=(
                                f"G.O.Ms.No.145 (24-09-2024) inserted Table-III(C) for Commercial Buildings, cutting mandatory side/rear setbacks "
                                f"on a {net_plot_sqm:.0f} sq.m plot at {effective_ht_for_table:.1f}m height from {old_res_row['other_sides']:.1f}m to {req_side_m:.1f}m "
                                f"and front setback from {old_res_row['front'][col]:.1f}m to {req_front_m:.1f}m."
                            ),
                            citation="G.O.Ms.No.145, MA&UD dt 24-09-2024 (Reform-3), Pages 1-2",
                            page_ref="Pages 1-2",
                            official_url=OFFICIAL_GO_URLS["GO_145_2024"],
                            conflict_id="CONF-05",
                            amendment_timeline=[
                                AmendmentStep(
                                    year_or_date="07-04-2012",
                                    document_title="G.O.Ms.No.168/2012 Table-III",
                                    rule_summary=f"Required {old_res_row['front'][col]:.1f}m front and {old_res_row['other_sides']:.1f}m side/rear setbacks.",
                                    status="SUPERSEDED",
                                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                                ),
                                AmendmentStep(
                                    year_or_date="24-09-2024",
                                    document_title="G.O.Ms.No.145/2024 Table-III(C)",
                                    rule_summary=f"Reduced commercial setbacks to {req_front_m:.1f}m front and {req_side_m:.1f}m sides/rear.",
                                    status="ACTIVE_WINNER",
                                    official_url=OFFICIAL_GO_URLS["GO_145_2024"],
                                ),
                            ],
                        )
                    )

    # Multiplex Special Override (G.O.486/2007 + G.O.342/2013 + G.O.8/2016)
    if bldg.occupancy_category == "MULTIPLEX_COMPLEX":
        req_min_road_m = max(req_min_road_m, 18.0)
        req_front_m = max(req_front_m, 12.0 if effective_ht_for_table <= 40.0 else (13.0 if effective_ht_for_table <= 45.0 else 15.0))
        if net_plot_sqm < 3000.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SPC-001A",
                    category="Podium & Special Typologies",
                    title="Multiplex Minimum Site Area (3,000 sq.m)",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value=">= 3000.0 sq.m site area",
                    proposed_value=f"{net_plot_sqm:.1f} sq.m",
                    explanation="G.O.Ms.No.486/2007 mandates a minimum plot size of 3,000 sq.m for Multiplex complexes.",
                    citation="G.O.Ms.No.486/2007 (Annexure-III of G.O.168, Page 282)",
                    official_url=OFFICIAL_GO_URLS["GO_486_2007"],
                )
            )
        if bldg.multiplex_has_hotel_in_same_block:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-SPC-001B",
                    category="Podium & Special Typologies",
                    title="Prohibition of Hotel / Habitable Rooms in Same Block as Multiplex Screens",
                    status="HARD_REJECT",
                    severity="CRITICAL",
                    required_value="Separate structural block for Hotel / Service Apartments",
                    proposed_value="Hotel/habitable rooms combined in Multiplex screen block",
                    explanation="Rule 3(a) of G.O.Ms.No.486/2007 prohibits Hotels or habitable areas inside the same block as Multiplex screens.",
                    citation="G.O.Ms.No.486/2007 Rule 3(a), Page 282",
                    official_url=OFFICIAL_GO_URLS["GO_486_2007"],
                )
            )

    # Minimum Approach Road Width Evaluation (Table-II / Table-IV)
    if effective_road_m + 1e-6 < req_min_road_m:
        narrow_ind_res_ok = (
            bldg.occupancy_category == "INDIVIDUAL_RESIDENTIAL"
            and effective_ht_for_table <= 12.0
            and plot.road_widening_surrender_sqm > 0
            and plot.will_surrender_road_widening_free
        )
        if not narrow_ind_res_ok:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-ROAD-010",
                    category="Approach Road & Layout Eligibility",
                    title="Minimum Abutting Existing Road Width (Rule 4 Table-II / Table-IV)",
                    status="VIOLATION",
                    severity="CRITICAL",
                    required_value=f">= {req_min_road_m:.1f} m statutory road width",
                    proposed_value=f"{effective_road_m:.1f} m existing road width",
                    explanation=(
                        f"For {bldg.occupancy_category} at {bldg.total_physical_height_m:.1f}m total height ({effective_ht_for_table:.1f}m excl. parking), "
                        f"minimum required existing road width is {req_min_road_m:.1f}m, whereas verified road width is {effective_road_m:.1f}m."
                    ),
                    remediation=(
                        f"Restrict height/occupancy to match {effective_road_m:.1f}m road eligibility, or execute Road Development Plan widening under Rule 5(f)(xiii)."
                    ),
                    citation="G.O.Ms.No.168/2012 Rule 4 Table-II Page 8 & Rule 7 Table-IV",
                    page_ref="Page 8",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )
    else:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ROAD-010",
                category="Approach Road & Layout Eligibility",
                title="Minimum Abutting Road Width Eligibility",
                status="PASS",
                severity="INFO",
                required_value=f">= {req_min_road_m:.1f} m",
                proposed_value=f"{effective_road_m:.1f} m",
                explanation=f"Verified road width ({effective_road_m:.1f}m) satisfies minimum {req_min_road_m:.1f}m requirement.",
                citation="G.O.Ms.No.168/2012 Rule 4 Table-II & Rule 5(f)(xvii)",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    # CRITICAL TRAP: Water Body Buffer + Building Setback Non-Overlap Check (Rule 3(a)(iii)(3))!
    buffer_non_overlap_ok = True
    if req_water_buffer_m > 0 and plot.distance_from_water_body_ftl_to_building_m is not None:
        min_ftl_to_wall_m = req_water_buffer_m + req_rear_m
        wb_ov_card = gaz_cards.get("lake_below_10ha_buffer_m") if plot.water_body_type == "LAKE_BELOW_10HA" else gaz_cards.get("lake_10ha_plus_buffer_m")
        if plot.distance_from_water_body_ftl_to_building_m + 1e-6 < min_ftl_to_wall_m:
            buffer_non_overlap_ok = False
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-SITE-003",
                        category="Site Restrictions & Buffers (Rule 3)",
                        title="Water-Body Buffer Zone Illegally Counted as Building Setback (Rule 3(a)(iii)(3))",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value=f">= {min_ftl_to_wall_m:.1f} m from FTL ({req_water_buffer_m:.1f}m Buffer + {req_rear_m:.1f}m Setback)",
                        proposed_value=f"{plot.distance_from_water_body_ftl_to_building_m:.1f} m total distance from FTL to building wall",
                        explanation=(
                            f"Rule 3(a)(iii)(3) explicitly mandates that the {req_water_buffer_m:.1f}m water-body buffer may be counted ONLY toward tot-lot/open space "
                            f"and NEVER toward building setbacks! Minimum wall distance from FTL must be {req_water_buffer_m:.1f}m + {req_rear_m:.1f}m = {min_ftl_to_wall_m:.1f}m."
                        ),
                        remediation=f"Push building footprint back by {(min_ftl_to_wall_m - plot.distance_from_water_body_ftl_to_building_m):.1f}m from lake/river/nala edge.",
                        citation="G.O.Ms.No.168/2012 Rule 3(a)(iii)(3), Page 4",
                        page_ref="Page 4",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    ),
                    wb_ov_card,
                )
            )

    # Setbacks Check (Front, Rear, Side 1, Side 2)
    front_ok = bldg.front_setback_m + 1e-6 >= req_front_m
    rear_ok = bldg.rear_setback_m + 1e-6 >= req_rear_m
    side1_ok = bldg.side1_setback_m + 1e-6 >= req_side_m
    side2_ok = bldg.side2_setback_m + 1e-6 >= req_side_m

    if not (front_ok and rear_ok and side1_ok and side2_ok):
        deficits = []
        if not front_ok:
            deficits.append(f"Front: {bldg.front_setback_m:.2f}m < {req_front_m:.2f}m")
        if not rear_ok:
            deficits.append(f"Rear: {bldg.rear_setback_m:.2f}m < {req_rear_m:.2f}m")
        if not side1_ok:
            deficits.append(f"Side-1: {bldg.side1_setback_m:.2f}m < {req_side_m:.2f}m")
        if not side2_ok:
            deficits.append(f"Side-2: {bldg.side2_setback_m:.2f}m < {req_side_m:.2f}m")
        add_finding(
            apply_gazette_card(
                RuleFinding(
                    rule_id="LOGIC-SETBACK-001",
                    category="Height, Setbacks & Envelope",
                    title=f"Mandatory Building Setback Shortfall ({setback_table_label})",
                    status="VIOLATION",
                    severity="CRITICAL",
                    required_value=f"Front >= {req_front_m:.2f}m | Rear/Sides >= {req_rear_m:.2f}m",
                    proposed_value=(
                        f"Front {bldg.front_setback_m:.2f}m | Rear {bldg.rear_setback_m:.2f}m | "
                        f"Side-1 {bldg.side1_setback_m:.2f}m | Side-2 {bldg.side2_setback_m:.2f}m"
                    ),
                    explanation=f"Setback violation detected under {setback_table_label}: {'; '.join(deficits)}.",
                    remediation="Adjust building footprint setbacks or avail up to 10% TDR setback relaxation (min 7m for High-Rise) under G.O.Ms.No.95/2026.",
                    citation=setback_table_label,
                    official_url=OFFICIAL_GO_URLS["GO_50_2019" if is_high_rise else ("GO_145_2024" if is_comm_like else "GO_168_2012")],
                ),
                setback_gaz_card,
            )
        )
    else:
        add_finding(
            apply_gazette_card(
                RuleFinding(
                    rule_id="LOGIC-SETBACK-001",
                    category="Height, Setbacks & Envelope",
                    title=f"Building Setback Envelope Compliance ({setback_table_label})",
                    status="PASS",
                    severity="INFO",
                    required_value=f"Front >= {req_front_m:.2f}m | Rear/Sides >= {req_rear_m:.2f}m",
                    proposed_value=(
                        f"Front {bldg.front_setback_m:.2f}m | Rear {bldg.rear_setback_m:.2f}m | "
                        f"Side-1 {bldg.side1_setback_m:.2f}m | Side-2 {bldg.side2_setback_m:.2f}m"
                    ),
                    explanation=f"All 4 building setbacks satisfy {setback_table_label}.",
                    citation=setback_table_label,
                    official_url=OFFICIAL_GO_URLS["GO_50_2019" if is_high_rise else ("GO_145_2024" if is_comm_like else "GO_168_2012")],
                ),
                setback_gaz_card,
            )
        )

    # Projections: Chajja (<=0.60m) & Balconies (0m NHR vs <=2.0m above 6m HR)
    if bldg.chajja_projection_m > 0.60:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-NHR-021A",
                category="Height, Setbacks & Envelope",
                title="Weather Shade / Chajja Projection Limit (Max 0.60m)",
                status="VIOLATION",
                severity="MEDIUM",
                required_value="<= 0.60 m chajja projection",
                proposed_value=f"{bldg.chajja_projection_m:.2f} m",
                explanation="Rule 6(a) caps weather-shade / cornice / chajja projection into mandatory setbacks at 0.60m.",
                citation="G.O.Ms.No.168/2012 Rule 6(a), Page 12",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )
    if bldg.balcony_projection_into_setback_m > 0:
        if not is_high_rise:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-NHR-021B",
                    category="Height, Setbacks & Envelope",
                    title="Zero Balcony Projection Permitted in Non-High-Rise Setbacks",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="0.00 m balcony projection into mandatory setbacks",
                    proposed_value=f"{bldg.balcony_projection_into_setback_m:.2f} m projection",
                    explanation="Rule 6(b) prohibits any balcony or corridor projection into mandatory setbacks of Non-High-Rise buildings.",
                    remediation="Measure setbacks clear from the outer face of balconies.",
                    citation="G.O.Ms.No.168/2012 Rule 6(b), Page 12",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )
        elif bldg.balcony_projection_into_setback_m > 2.0 or bldg.balcony_min_height_from_ground_m < 6.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-HR-017",
                    category="Height, Setbacks & Envelope",
                    title="High-Rise Balcony Projection Limit (<= 2.0m Above 6.0m Height)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="Projection <= 2.0 m starting >= 6.0 m above ground",
                    proposed_value=f"{bldg.balcony_projection_into_setback_m:.2f} m at {bldg.balcony_min_height_from_ground_m:.1f} m height",
                    explanation="Rule 7(a)(xiv) allows up to 2.0m balcony projection in High-Rises only from 6.0m height upwards.",
                    citation="G.O.Ms.No.168/2012 Rule 7(a)(xiv), Page 14",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

    # Tot-Lot (5% NHR >750 sq.m / >2000 sq.m Ind vs 10% HR / Group Dev) & Transformer 3x3m
    req_tot_lot_pct = 0.0
    if is_high_rise or bldg.is_group_development_scheme:
        req_tot_lot_pct = 10.0
    elif is_ind_like and net_plot_sqm > 2000.0:
        req_tot_lot_pct = 5.0
    elif not is_ind_like and not is_comm_like and net_plot_sqm > 750.0:
        req_tot_lot_pct = 5.0

    if req_tot_lot_pct > 0:
        req_tot_sqm = round((req_tot_lot_pct / 100.0) * net_plot_sqm, 2)
        if bldg.tot_lot_area_sqm + 0.5 < req_tot_sqm or bldg.tot_lot_min_width_m < 3.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-TOTLOT-001",
                    category="Height, Setbacks & Envelope",
                    title=f"Mandatory {req_tot_lot_pct:.0f}% Organized Open Space (Tot-Lot)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value=f">= {req_tot_sqm:.1f} sq.m ({req_tot_lot_pct:.0f}% net site area) & min width >= 3.0 m",
                    proposed_value=f"{bldg.tot_lot_area_sqm:.1f} sq.m (min width {bldg.tot_lot_min_width_m:.1f} m)",
                    explanation=f"Organized tot-lot open space over and above setbacks must be at least {req_tot_lot_pct:.0f}% of site area (allowed on podium roof if podium provided).",
                    remediation=f"Earmark >= {req_tot_sqm:.1f} sq.m tot-lot with >= 3.0m width.",
                    citation="G.O.Ms.No.168/2012 Rule 5(f)(v) & Rule 7(a)(vii)",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

    if net_plot_sqm >= 750.0 and not bldg.has_transformer_3x3m_space:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-NHR-014",
                category="Height, Setbacks & Envelope",
                title="3m x 3m Distribution Transformer / Public Utility Space",
                status="VIOLATION",
                severity="MEDIUM",
                required_value="3.0 m x 3.0 m (9.0 sq.m) utility space on plots >= 750 sq.m",
                proposed_value="Not demarcated",
                explanation="Rule 5(f)(vii) mandates earmarking a 3m x 3m transformer space on plots >= 750 sq.m.",
                citation="G.O.Ms.No.168/2012 Rule 5(f)(vii), Page 10",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    # =========================================================================
    # MODULE 6: PARKING (TABLE-V 2024), CELLARS, STILTS, RAMPS & EV CHARGING
    # =========================================================================
    if bldg.occupancy_category != "INDIVIDUAL_RESIDENTIAL":
        cure_col = in_cure
        it_park_ov, c_it_pk = gaz_val("cure_it_ites_mall_multiplex_parking_pct", 60.0)
        comm_park_ov, c_cm_pk = gaz_val("cure_commercial_office_hotel_parking_pct", 40.0)
        res_park_ov, c_rs_pk = gaz_val("cure_residential_apartment_parking_pct", 30.0)
        park_gaz_card: Optional[dict] = None

        if bldg.occupancy_category == "MULTIPLEX_COMPLEX":
            park_pct = it_park_ov if cure_col else 50.0
            park_gaz_card = c_it_pk if cure_col else None
        elif bldg.occupancy_category == "IT_ITES_COMPLEX" or (bldg.occupancy_category == "RETAIL_SHOPPING_MALL" and bldg.total_habitable_bua_sqm > 4000.0):
            park_pct = it_park_ov if cure_col else 50.0
            park_gaz_card = c_it_pk if cure_col else None
        elif bldg.occupancy_category in ("HOTEL_HOSPITALITY", "COMMERCIAL_OFFICE", "RETAIL_SHOPPING_MALL", "FUNCTION_HALL_AUDITORIUM") or (
            is_high_rise and is_comm_like
        ):
            park_pct = comm_park_ov if cure_col else 30.0
            park_gaz_card = c_cm_pk if cure_col else None
        elif is_ind_like:
            park_pct = 15.0 if cure_col else 10.0
        elif bldg.occupancy_category == "MIXED_USE":
            comm_p = (comm_park_ov if cure_col else 30.0) / 100.0 * bldg.commercial_component_bua_sqm
            res_p = (res_park_ov / 100.0) * bldg.residential_component_bua_sqm
            park_pct = round(((comm_p + res_p) / max(bldg.total_habitable_bua_sqm, 1.0)) * 100.0, 2)
        else:
            park_pct = res_park_ov
            park_gaz_card = c_rs_pk

        req_park_sqm = round((park_pct / 100.0) * bldg.total_habitable_bua_sqm, 2)
        req_visitors_sqm = round(0.10 * req_park_sqm, 2)
        stilt_deemed_ok = (
            bldg.occupancy_category in ("RESIDENTIAL_APARTMENT", "GROUP_HOUSING")
            and net_plot_sqm <= 750.0
            and bldg.has_stilt_floor
            and bldg.entire_stilt_for_parking
        )

        if not stilt_deemed_ok and bldg.provided_parking_area_sqm + 1.0 < req_park_sqm:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-PARK-001",
                        category="Parking, Cellars, Ramps & EV",
                        title=f"Table-V Off-Street Parking Area Shortfall ({park_pct:.0f}% of BUA)",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f">= {req_park_sqm:.1f} sq.m ({park_pct:.1f}% of {bldg.total_habitable_bua_sqm:.0f} sq.m BUA)",
                        proposed_value=f"{bldg.provided_parking_area_sqm:.1f} sq.m provided",
                        explanation=f"Provided parking falls short of {park_pct:.1f}% Table-V requirement by {(req_park_sqm - bldg.provided_parking_area_sqm):.1f} sq.m.",
                        remediation="Add basement/stilt/mechanized 2-tier stack parking (clear height >= 4.5m) or reduce BUA.",
                        citation="G.O.Ms.No.168/2012 Rule 13 Table-V Pages 17-18 & G.O.Ms.No.143/2024 Page 4",
                        official_url=OFFICIAL_GO_URLS["GO_143_2024"],
                    ),
                    park_gaz_card,
                )
            )
        else:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-PARK-001",
                        category="Parking, Cellars, Ramps & EV",
                        title="Table-V Off-Street Parking Provision",
                        status="PASS",
                        severity="INFO",
                        required_value="Full Stilt Deemed Compliant (<=750 sq.m Res)" if stilt_deemed_ok else f">= {req_park_sqm:.1f} sq.m ({park_pct:.0f}%)",
                        proposed_value=f"{bldg.provided_parking_area_sqm:.1f} sq.m",
                        explanation="Off-street parking meets statutory Table-V requirement.",
                        citation="G.O.Ms.No.168/2012 Rule 13 Table-V & G.O.Ms.No.143/2024 Page 4",
                        official_url=OFFICIAL_GO_URLS["GO_143_2024"],
                    ),
                    park_gaz_card,
                )
            )

        if not stilt_deemed_ok and (bldg.visitors_parking_area_sqm + 0.5 < req_visitors_sqm or bldg.visitors_parking_in_front_setback):
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-PARK-003",
                    category="Parking, Cellars, Ramps & EV",
                    title="10% Visitors' Parking Provision & Front Setback Ban",
                    status="VIOLATION",
                    severity="MEDIUM",
                    required_value=f">= {req_visitors_sqm:.1f} sq.m (10% of parking) & NOT in front setback",
                    proposed_value=f"{bldg.visitors_parking_area_sqm:.1f} sq.m (In front setback: {bldg.visitors_parking_in_front_setback})",
                    explanation="Rule 13(c)(xii) requires +10% visitors' parking and prohibits placing visitors' parking in the front setback.",
                    citation="G.O.Ms.No.168/2012 Rule 13(c)(xii), Page 19",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

        if bldg.has_stilt_floor and bldg.stilt_watchman_wc_sqm > 25.0:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-PARK-014",
                    category="Parking, Cellars, Ramps & EV",
                    title="Stilt Floor Watchman Room & WC Area Cap (Max 25.0 sq.m)",
                    status="VIOLATION",
                    severity="MEDIUM",
                    required_value="<= 25.0 sq.m common watchman/WC on stilt floor",
                    proposed_value=f"{bldg.stilt_watchman_wc_sqm:.1f} sq.m",
                    explanation="Rule 13(c)(vi) restricts watchman cubicle + 2 WCs on stilt floor to a combined maximum of 25.0 sq.m.",
                    citation="G.O.Ms.No.168/2012 Rule 13(c)(vi), Page 19",
                    official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                )
            )

        if bldg.num_cellars > 0:
            min_cellar_plot = 500.0 if is_comm_like else 750.0
            if net_plot_sqm < min_cellar_plot and plot.road_widening_surrender_sqm <= 0:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-PARK-010",
                        category="Parking, Cellars, Ramps & EV",
                        title="Minimum Plot Area for Cellar / Basement Construction",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f">= {min_cellar_plot:.0f} sq.m net plot area",
                        proposed_value=f"{net_plot_sqm:.1f} sq.m with {bldg.num_cellars} cellar(s)",
                        explanation=f"Cellar construction requires minimum {min_cellar_plot:.0f} sq.m plot area (Rule 13(b)(i) / Rule 5(d)).",
                        citation="G.O.Ms.No.168/2012 Rule 13(b)(i) Page 18 & Rule 5(d) Page 10",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )
            base_c_sb = 1.5 if net_plot_sqm <= 1000.0 else (2.0 if net_plot_sqm <= 2000.0 else 3.0)
            req_cellar_sb = (
                (9.0 if effective_ht_for_table > 55.0 else 7.0)
                if bldg.has_podium_parking
                else (base_c_sb + 0.5 * (bldg.num_cellars - 1))
            )
            if bldg.cellar_setback_from_boundary_m + 1e-6 < req_cellar_sb:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-PARK-011",
                        category="Parking, Cellars, Ramps & EV",
                        title="Cellar Retaining Wall Property-Line Setback",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f">= {req_cellar_sb:.2f} m cellar setback for {bldg.num_cellars} cellar(s)",
                        proposed_value=f"{bldg.cellar_setback_from_boundary_m:.2f} m",
                        explanation="Rule 13(c)(x) mandates 1.5m/2.0m/3.0m + 0.5m per additional cellar (or podium setback if podium built).",
                        citation="G.O.Ms.No.168/2012 Rule 13(c)(x) Pages 19-20 & G.O.103/2021 Page 2",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )
            if bldg.cellar_ventilation_pct < 2.5 or bldg.cellar_utilities_pct > 10.0:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-PARK-012",
                        category="Parking, Cellars, Ramps & EV",
                        title="Cellar Ventilation (>= 2.5%) & Utilities Cap (<= 10%)",
                        status="VIOLATION",
                        severity="MEDIUM",
                        required_value="Ventilation >= 2.5% & Utilities <= 10.0%",
                        proposed_value=f"Ventilation {bldg.cellar_ventilation_pct:.1f}% & Utilities {bldg.cellar_utilities_pct:.1f}%",
                        explanation="Rule 13(c)(iii) & (xi) require >=2.5% natural ventilation and <=10% plant/utilities in basements.",
                        citation="G.O.Ms.No.168/2012 Pages 18 & 20",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )
            if bldg.basement_transformer_type == "OIL_FILLED":
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-FIRE-016",
                        category="Fire, NBC & Accessibility",
                        title="Prohibition of Oil-Filled Electrical Transformer in Basement",
                        status="HARD_REJECT",
                        severity="CRITICAL",
                        required_value="Dry-Type Transformer ONLY (2-hr fire-rated room)",
                        proposed_value="Oil-filled transformer in basement",
                        explanation="Oil-filled transformers are strictly prohibited in basements due to explosion/smoke hazard.",
                        citation="G.O.Ms.No.168/2012 Annexure-IV Page 307 & NBC 2016 Part-4",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )

            ramps_ok = (
                ((bldg.num_vehicular_ramps >= 2 and bldg.min_ramp_width_m >= 3.6) or (bldg.num_vehicular_ramps >= 1 and bldg.min_ramp_width_m >= 5.4))
                and bldg.ramp_slope_denominator >= 8.0
                and not bldg.ramp_in_front_setback
            )
            if not ramps_ok:
                add_finding(
                    RuleFinding(
                        rule_id="LOGIC-PARK-015",
                        category="Parking, Cellars, Ramps & EV",
                        title="Basement / Upper-Parking Ramp Width, Slope (<= 1:8) & Setback Location",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value="2x3.6m or 1x5.4m ramp, slope <= 1:8, zero ramp in front setback",
                        proposed_value=f"{bldg.num_vehicular_ramps}x{bldg.min_ramp_width_m:.1f}m, slope 1:{bldg.ramp_slope_denominator:.1f}, front_sb={bldg.ramp_in_front_setback}",
                        explanation="Rule 13(c)(vii) mandates 2 ramps of 3.6m (or 1 two-way ramp of 5.4m) with slope not steeper than 1:8 and prohibits ramps in front setback.",
                        citation="G.O.Ms.No.168/2012 Rule 13(c)(vii), Page 19",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    )
                )

        if not bldg.has_ev_charging_provision:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-PARK-017",
                    category="Parking, Cellars, Ramps & EV",
                    title="Mandatory EV Charging Infrastructure (G.O.Ms.No.49/2023)",
                    status="VIOLATION",
                    severity="MEDIUM",
                    required_value="CEA/MoP Compliant EV Charging Bays demarcated",
                    proposed_value="Missing EV charging provision",
                    explanation="G.O.Ms.No.62/2020 & G.O.Ms.No.49/2023 (AMRUT 2.0) mandate EV charging infrastructure in all buildings except individual houses.",
                    citation="G.O.Ms.No.49 dt 31-03-2023 Rule 15(f), Page 1",
                    official_url=OFFICIAL_GO_URLS["GO_49_2023"],
                )
            )

        # Phase 2 Live e-Gazette Rule: Dedicated EV Charging Bay % Quota (G.O.Ms.No. 102/2026)
        if gaz_connected and "ev_fast_charging_bays_min_pct" in gaz_cards:
            req_ev_pct, c_ev = gaz_val("ev_fast_charging_bays_min_pct", 5.0)
            if bldg.ev_charging_bays_pct_provided + 1e-6 < req_ev_pct:
                add_finding(
                    apply_gazette_card(
                        RuleFinding(
                            rule_id="LOGIC-GAZ-EV-001",
                            category="Parking, Cellars, Ramps & EV",
                            title=f"Dedicated EV Charging Bay Quota Shortfall (>={req_ev_pct:.1f}% — Live e-Gazette)",
                            status="VIOLATION",
                            severity="HIGH",
                            required_value=f">= {req_ev_pct:.1f}% of provided parking bays equipped with metered EV chargers",
                            proposed_value=f"{bldg.ev_charging_bays_pct_provided:.1f}% EV charging bays demarcated",
                            explanation=(
                                f"Under newly scraped Telangana e-Gazette Order {c_ev['go_number']} ({c_ev['rule_clause']}), "
                                f"at least {req_ev_pct:.1f}% of parking bays must be dedicated EV charging bays (proposed: {bldg.ev_charging_bays_pct_provided:.1f}%)."
                            ),
                            remediation=f"Increase dedicated EV charging bay allocation in parking drawings from {bldg.ev_charging_bays_pct_provided:.1f}% to >= {req_ev_pct:.1f}%.",
                            citation=f"{c_ev['go_number']} dt {c_ev['issue_date']}",
                            official_url=c_ev.get("pdf_url"),
                        ),
                        c_ev,
                    )
                )
            else:
                add_finding(
                    apply_gazette_card(
                        RuleFinding(
                            rule_id="LOGIC-GAZ-EV-001",
                            category="Parking, Cellars, Ramps & EV",
                            title=f"Dedicated EV Charging Bay Quota Verified (>={req_ev_pct:.1f}% — Live e-Gazette)",
                            status="PASS",
                            severity="INFO",
                            required_value=f">= {req_ev_pct:.1f}% EV charging bays",
                            proposed_value=f"{bldg.ev_charging_bays_pct_provided:.1f}% EV charging bays",
                            explanation=f"Satisfies Telangana e-Gazette {c_ev['go_number']} quantified EV charging bay quota.",
                            citation=f"{c_ev['go_number']} dt {c_ev['issue_date']}",
                            official_url=c_ev.get("pdf_url"),
                        ),
                        c_ev,
                    )
                )

    # =========================================================================
    # MODULE 7: MANDATORY HIGH-RISE TDR LOADING (G.O.Ms.No.95 dt 21-03-2026!)
    # =========================================================================
    mandatory_tdr_total_sqm = 0.0
    mandatory_tdr_permit_sqm = 0.0
    mandatory_tdr_oc_sqm = 0.0

    if is_high_rise and total_upper_floors > 10:
        tdr_11_20_pct, c_tdr1 = gaz_val("tdr_floors_11_to_20_pct", 3.0)
        tdr_gt_20_pct, c_tdr2 = gaz_val("tdr_above_20_floors_pct", 5.0)
        if total_upper_floors <= 20:
            bua_above_10 = bldg.bua_floors_11_to_20_sqm if bldg.bua_floors_11_to_20_sqm > 0 else (
                bldg.total_habitable_bua_sqm * ((total_upper_floors - 10) / max(total_upper_floors, 1))
            )
            mandatory_tdr_total_sqm = round((tdr_11_20_pct / 100.0) * bua_above_10, 2)
            slab_desc = f"{tdr_11_20_pct:g}% of BUA above 10th floor (11-20 floors)"
            old_go16_tdr = round(0.10 * bua_above_10, 2)
            tdr_active_card = c_tdr1
        else:
            bua_above_20 = bldg.bua_above_20_floors_sqm if bldg.bua_above_20_floors_sqm > 0 else (
                bldg.total_habitable_bua_sqm * ((total_upper_floors - 20) / max(total_upper_floors, 1))
            )
            mandatory_tdr_total_sqm = round((tdr_gt_20_pct / 100.0) * bua_above_20, 2)
            slab_desc = f"{tdr_gt_20_pct:g}% of BUA above 20th floor (>20 floors)"
            old_go16_tdr = round(0.10 * (bldg.bua_floors_11_to_20_sqm + bua_above_20), 2)
            tdr_active_card = c_tdr2

        mandatory_tdr_permit_sqm = round(0.50 * mandatory_tdr_total_sqm, 2)
        mandatory_tdr_oc_sqm = round(mandatory_tdr_total_sqm - mandatory_tdr_permit_sqm, 2)

        timeline_tdr = [
            AmendmentStep(
                year_or_date="07-04-2012",
                document_title="G.O.Ms.No.168/2012 Rule 17",
                rule_summary="0% mandatory TDR (TDR was purely optional).",
                status="SUPERSEDED",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            ),
            AmendmentStep(
                year_or_date="16-01-2026",
                document_title="G.O.Ms.No.16/2026 Rule 17(f)(xii)",
                rule_summary=f"Mandated flat 10% TDR on BUA above 10th floor ({old_go16_tdr:.1f} sq.m).",
                status="SUPERSEDED",
                official_url=OFFICIAL_GO_URLS["GO_16_2026"],
            ),
            AmendmentStep(
                year_or_date="21-03-2026",
                document_title="G.O.Ms.No.95/2026 Clause 5(vi)",
                rule_summary="Amended 64 days later to 3% (11-20 floors) / 5% (>20 floors), 50% at Permit + 50% before OC.",
                status="ACTIVE_WINNER",
                official_url=OFFICIAL_GO_URLS["GO_95_2026"],
            ),
        ]

        if bldg.tdr_submitted_at_permit_sqm + 0.5 < mandatory_tdr_permit_sqm:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-TDR-025",
                        category="TDR & Road Widening (2026 Regime)",
                        title="Mandatory High-Rise TDR Shortfall Above 10th Floor",
                        status="VIOLATION",
                        severity="CRITICAL",
                        required_value=f">= {mandatory_tdr_permit_sqm:.2f} sq.m TDR at Permit (50% of {mandatory_tdr_total_sqm:.2f} sq.m total; {slab_desc})",
                        proposed_value=f"{bldg.tdr_submitted_at_permit_sqm:.2f} sq.m TDR submitted at Permit",
                        explanation=(
                            f"A {total_upper_floors}-floor High-Rise requires {mandatory_tdr_total_sqm:.2f} sq.m mandatory TDR ({slab_desc}), "
                            f"with 50% ({mandatory_tdr_permit_sqm:.2f} sq.m) due at Building Permit stage."
                        ),
                        remediation=f"Purchase and link >= {mandatory_tdr_permit_sqm:.2f} sq.m TDR certificate from HMDA/GHMC Online TDR Bank before sanction.",
                        citation="G.O.Ms.No.95, MA&UD dt 21-03-2026 Clause 5(vi), Page 2",
                        page_ref="Page 2",
                        official_url=OFFICIAL_GO_URLS["GO_95_2026"],
                        conflict_id="CONF-03",
                        amendment_timeline=timeline_tdr,
                    ),
                    tdr_active_card if (tdr_active_card and tdr_active_card.get("is_extraordinary_amendment")) else None,
                )
            )
        else:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-TDR-025",
                        category="TDR & Road Widening (2026 Regime)",
                        title="Mandatory High-Rise TDR Loading Verified (G.O.Ms.No.95/2026 Overriding G.O.16/2026)",
                        status="CONFLICT_RESOLVED",
                        severity="INFO",
                        required_value=f">= {mandatory_tdr_permit_sqm:.2f} sq.m at Permit ({slab_desc}; total {mandatory_tdr_total_sqm:.2f} sq.m)",
                        proposed_value=f"{bldg.tdr_submitted_at_permit_sqm:.2f} sq.m TDR submitted at Permit",
                        explanation=(
                            f"G.O.Ms.No.95 (21-03-2026) replaced G.O.Ms.No.16 (16-01-2026) flat 10% TDR ({old_go16_tdr:.1f} sq.m) with {slab_desc} "
                            f"({mandatory_tdr_total_sqm:.2f} sq.m total; {mandatory_tdr_permit_sqm:.2f} sq.m upfront + {mandatory_tdr_oc_sqm:.2f} sq.m before OC). Upfront quota satisfied."
                        ),
                        citation="G.O.Ms.No.95 dt 21-03-2026 Clause 5(vi), Page 2",
                        page_ref="Page 2",
                        official_url=OFFICIAL_GO_URLS["GO_95_2026"],
                        conflict_id="CONF-03",
                        amendment_timeline=timeline_tdr,
                    ),
                    tdr_active_card if (tdr_active_card and tdr_active_card.get("is_extraordinary_amendment")) else None,
                )
            )

    if bldg.tdr_additional_floors_claimed > 0 and net_plot_sqm > 2000.0:
        max_tdr_flrs = 5 if effective_road_m >= 24.0 else (4 if effective_road_m >= 18.0 else (3 if effective_road_m >= 12.0 else 0))
        if bldg.tdr_additional_floors_claimed > max_tdr_flrs:
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-TDR-022",
                    category="TDR & Road Widening (2026 Regime)",
                    title="Maximum Additional TDR Floors Cap (G.O.Ms.No.95/2026)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value=f"<= +{max_tdr_flrs} additional TDR floors on {effective_road_m:.1f} m road",
                    proposed_value=f"+{bldg.tdr_additional_floors_claimed} TDR floors claimed",
                    explanation="G.O.Ms.No.95/2026 allows +3 floors (40ft road), +4 floors (60ft road), and +5 floors (80ft+ road) on plots > 2000 sq.m.",
                    citation="G.O.Ms.No.95/2026 Clause 5(v), Page 2",
                    official_url=OFFICIAL_GO_URLS["GO_95_2026"],
                )
            )

    # =========================================================================
    # MODULE 8: FIRE NOC (OCT 7, 2026 REVISION!), NBC & BARRIER-FREE ACCESS
    # =========================================================================
    is_res_occ = bldg.occupancy_category in ("INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT", "GROUP_HOUSING")
    is_assembly_school = bldg.occupancy_category in ("SCHOOL_EDUCATIONAL", "MULTIPLEX_COMPLEX", "FUNCTION_HALL_AUDITORIUM")

    res_fire_ov, c_res_fire = gaz_val("res_fire_noc_min_height_m", 24.0)
    comm_fire_ov, c_comm_fire = gaz_val("comm_fire_noc_min_height_m", 15.0)
    fcc_ht_ov, c_fcc_ht = gaz_val("fcc_and_refuge_min_height_m", 24.0)
    active_fire_card: Optional[dict] = None

    if is_res_occ:
        res_thresh = res_fire_ov if plot.application_date >= "2026-10-07" else 18.0
        active_fire_card = c_res_fire
        fire_noc_needed = bldg.total_physical_height_m >= res_thresh
        # Showcase CONF-02 if Residential height is between 18.0m and <res_thresh!
        if 18.0 <= bldg.total_physical_height_m < res_thresh and plot.application_date >= "2026-10-07":
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-FIRE-001",
                    category="Fire, NBC & Accessibility",
                    title=f"Provisional Fire NOC Exempt for Residential < {res_thresh:.1f}m (Oct 7, 2026 Revision!)",
                    status="CONFLICT_RESOLVED",
                    severity="INFO",
                    required_value=f"Fire NOC required only at >= {res_thresh:.1f} m for Residential (was >= 18.0 m)",
                    proposed_value=f"{bldg.total_physical_height_m:.2f} m total height -> Provisional Fire NOC NOT Required",
                    explanation=(
                        f"Both 2012 G.O.168 Rule 5(f)(xv) and legacy portal text state 18.0m for Residential Fire NOC. "
                        f"Effective 07-10-2026, TGFD Circular Memo Rc.No. 3455/MSB/2026 set the Residential Apartment Provisional Fire NOC threshold "
                        f"to {res_thresh:.1f}m and above — exempting this {bldg.total_physical_height_m:.2f}m residential building!"
                    ),
                    citation="TGFD Circular Memo Rc.No. 3455/MSB/2026 dt 07-10-2026",
                    official_url=OFFICIAL_GO_URLS["FIRE_CIRCULAR_2026"],
                    conflict_id="CONF-02",
                    amendment_timeline=[
                        AmendmentStep(
                            year_or_date="07-04-2012",
                            document_title="G.O.Ms.No.168/2012 Rule 5(f)(xv) & Sec 13 Fire Act",
                            rule_summary="Provisional Fire NOC required for Residential buildings >= 18.0m height.",
                            status="SUPERSEDED",
                            official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                        ),
                        AmendmentStep(
                            year_or_date="07-10-2026",
                            document_title="TGFD Circular Memo Rc.No. 3455/MSB/2026",
                            rule_summary="Raised Residential Apartment Provisional Fire NOC threshold to 24.0m and above.",
                            status="ACTIVE_WINNER",
                            official_url=OFFICIAL_GO_URLS["FIRE_CIRCULAR_2026"],
                        ),
                    ],
                )
            )
    elif is_assembly_school:
        fire_noc_needed = effective_gross_plot_sqm >= 500.0 or bldg.total_physical_height_m >= 6.0
    else:
        fire_noc_needed = bldg.total_physical_height_m >= comm_fire_ov
        active_fire_card = c_comm_fire

    if fire_noc_needed and "PROVISIONAL_FIRE_NOC" not in uploaded_set:
        add_finding(
            apply_gazette_card(
                RuleFinding(
                    rule_id="LOGIC-FIRE-002",
                    category="Fire, NBC & Accessibility",
                    title="Mandatory Provisional Fire NOC & Certified Fire Drawings",
                    status="MISSING_DOCUMENT",
                    severity="CRITICAL",
                    required_value="DG Telangana Fire Services Provisional Fire NOC (14-day SLA)",
                    proposed_value=f"Height {bldg.total_physical_height_m:.1f}m — Fire NOC not uploaded in dossier",
                    explanation=(
                        f"Provisional Fire NOC is mandatory for {bldg.occupancy_category} at {bldg.total_physical_height_m:.1f}m height "
                        f"(Active Thresholds: Res >={res_fire_ov:.1f}m, Comm/Hotel/Hospital/Ind >={comm_fire_ov:.1f}m, School/Assembly >=500 sq.m or >=6m)."
                    ),
                    remediation="Attach Provisional Fire NOC & certified Fire Safety Drawings for BuildNow Single-Window Fire Services referral.",
                    citation="TGFD Rc.No. 3455/MSB/2026 dt 07-10-2026 & G.O.168 Rule 5(f)(xv)",
                    official_url=OFFICIAL_GO_URLS["FIRE_CIRCULAR_2026"],
                ),
                active_fire_card,
            )
        )

    if is_high_rise and not bldg.has_fire_escape_stair_and_lift:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-FIRE-010",
                category="Fire, NBC & Accessibility",
                title="Dedicated Fire Escape Staircase & Fire Lift (>= 21.0m High-Rise)",
                status="VIOLATION",
                severity="CRITICAL",
                required_value=">= 1 Dedicated Fire Staircase + >= 1 Fire Lift",
                proposed_value="Missing dedicated fire stair / fire lift",
                explanation="Rule 15(b)(i) mandates at least one dedicated fire escape staircase and fire lift in all High-Rise buildings.",
                citation="G.O.Ms.No.168/2012 Rule 15(b)(i), Page 21",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    if bldg.total_physical_height_m >= fcc_ht_ov and (not bldg.has_fire_command_centre_and_tower or not bldg.has_refuge_areas):
        add_finding(
            apply_gazette_card(
                RuleFinding(
                    rule_id="LOGIC-FIRE-011",
                    category="Fire, NBC & Accessibility",
                    title=f"Fire Command Centre (FCC), Fire Tower & Refuge Areas (>= {fcc_ht_ov:.1f}m)",
                    status="VIOLATION",
                    severity="HIGH",
                    required_value="Ground-floor FCC (>=9 sq.m) + Pressurized Fire Tower + Refuge Areas",
                    proposed_value=f"FCC/Tower: {bldg.has_fire_command_centre_and_tower}, Refuge: {bldg.has_refuge_areas}",
                    explanation=f"Fire Command Centre, Fire Tower, and Refuge Areas are mandatory at >={fcc_ht_ov:.1f}m height.",
                    remediation=f"Demarcate 9 sq.m ground-floor FCC, pressurized Fire Tower, and refuge bays (>={fcc_ht_ov:.1f}m trigger).",
                    citation="TGFD Rc.No. 3455/MSB/2026 & NBC 2016 Part-4",
                    official_url=OFFICIAL_GO_URLS["FIRE_CIRCULAR_2026"],
                ),
                c_fcc_ht,
            )
        )

    req_stair_w = (
        2.00
        if bldg.occupancy_category in ("MULTIPLEX_COMPLEX", "FUNCTION_HALL_AUDITORIUM", "HOSPITAL_NURSING_HOME", "RETAIL_SHOPPING_MALL")
        else (1.50 if (is_comm_like or is_ind_like or bldg.occupancy_category in ("SCHOOL_EDUCATIONAL", "COLLEGE_HIGHER_ED")) else (1.25 if bldg.occupancy_category != "INDIVIDUAL_RESIDENTIAL" else 1.00))
    )
    if bldg.staircase_width_m + 1e-6 < req_stair_w:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-FIRE-012",
                category="Fire, NBC & Accessibility",
                title="NBC 2016 Minimum Clear Staircase Width",
                status="VIOLATION",
                severity="HIGH",
                required_value=f">= {req_stair_w:.2f} m clear width for {bldg.occupancy_category}",
                proposed_value=f"{bldg.staircase_width_m:.2f} m",
                explanation="Staircase width falls below NBC 2016 Part-4 minimum occupant egress requirement.",
                citation="G.O.Ms.No.50/2019 (adopting NBC 2016 Part-4 Clause 4.4)",
                official_url=OFFICIAL_GO_URLS["GO_50_2019"],
            )
        )

    if bldg.min_habitable_room_area_sqm < 9.5 or bldg.min_room_width_m < 2.4 or bldg.plinth_height_m < 0.45:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-NBC-001",
                category="Fire, NBC & Accessibility",
                title="NBC 2016 Habitable Room Size (>=9.5 sq.m, >=2.4m) & Plinth Height (>=0.45m)",
                status="VIOLATION",
                severity="MEDIUM",
                required_value="Room >= 9.5 sq.m (width >= 2.4m) & Plinth >= 0.45 m",
                proposed_value=f"Room {bldg.min_habitable_room_area_sqm:.1f} sq.m ({bldg.min_room_width_m:.1f}m), Plinth {bldg.plinth_height_m:.2f}m",
                explanation="Habitable room dimensions or plinth flood-protection height fall below NBC 2016 minimums.",
                citation="G.O.Ms.No.50/2019 Page 1 & NBC 2016 Part-3",
                official_url=OFFICIAL_GO_URLS["GO_50_2019"],
            )
        )

    # Barrier-Free Accessibility (Annexure-V — mandatory for all public/commercial/institutional/hotel/hospital)
    needs_barrier_free = bldg.occupancy_category not in ("INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT")
    if needs_barrier_free and (
        not bldg.has_barrier_free_ramp_1_12
        or bldg.barrier_free_ramp_width_m < 1.5
        or not bldg.has_accessible_toilet_and_lift
        or not bldg.has_disabled_parking_bay
    ):
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ACC-001",
                category="Fire, NBC & Accessibility",
                title="Barrier-Free Accessibility Compliance (Annexure-V / Rule 26(f) OC Gate)",
                status="VIOLATION",
                severity="HIGH",
                required_value="1:12 Wheelchair Ramp (>=1.5m wide) + Accessible WC + Lift + 3.6m Disabled Bay",
                proposed_value=f"Ramp: {bldg.has_barrier_free_ramp_1_12} ({bldg.barrier_free_ramp_width_m:.1f}m), WC/Lift: {bldg.has_accessible_toilet_and_lift}",
                explanation="Rule 15(a)(v) & Annexure-V mandate barrier-free access in all public/commercial/hospitality/institutional buildings (verified prior to OC under Rule 26(f)).",
                citation="G.O.Ms.No.168/2012 Rule 15(a)(v), Rule 26(f) & Annexure-V Pages 312-321",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    # =========================================================================
    # MODULE 9: ENVIRONMENT — COOL ROOF, AMRUT 2.0, RWH, STP, SOLAR, SEIAA EC
    # =========================================================================
    req_sri_val, c_sri = gaz_val("cool_roof_min_sri", 90.0)
    req_sri_int = int(round(req_sri_val))
    cool_roof_req = (not is_res_occ) or (effective_gross_plot_sqm >= 500.0)
    if cool_roof_req:
        if not (bldg.has_cool_roof_spec and bldg.cool_roof_sri >= req_sri_int and bldg.solar_reflectance >= 0.70 and bldg.thermal_emittance >= 0.75):
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-ENV-001",
                        category="Environment, Cool Roof & AMRUT 2.0",
                        title="Telangana Cool Roof Policy Specification (G.O.Ms.No.50/2023)",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f"SRI >= {req_sri_int}, Solar Reflectance >= 0.70, Thermal Emittance >= 0.75",
                        proposed_value=f"Spec={bldg.has_cool_roof_spec}, SRI={bldg.cool_roof_sri}, Refl={bldg.solar_reflectance:.2f}, Emit={bldg.thermal_emittance:.2f}",
                        explanation=f"Mandatory Cool Roof thermal specification requires SRI >= {req_sri_int} for all non-residential buildings and residential plots >= 500 sq.m.",
                        remediation=f"Upgrade Cool Roof terrace coating to SRI >= {req_sri_int} (strictly verified before OC).",
                        citation="G.O.Ms.No.50, MA&UD dt 31-03-2023",
                        official_url=OFFICIAL_GO_URLS["GO_50_2023"],
                    ),
                    c_sri,
                )
            )
        else:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-ENV-001",
                        category="Environment, Cool Roof & AMRUT 2.0",
                        title="Telangana Cool Roof Policy Compliance (G.O.Ms.No.50/2023)",
                        status="PASS",
                        severity="INFO",
                        required_value=f"SRI >= {req_sri_int}, Reflectance >= 0.70, Emittance >= 0.75",
                        proposed_value=f"SRI {bldg.cool_roof_sri}, Reflectance {bldg.solar_reflectance:.2f}, Emittance {bldg.thermal_emittance:.2f}",
                        explanation="Terrace Cool Roof thermal specification meets active Cool Roof Policy.",
                        citation="G.O.Ms.No.50 dt 31-03-2023",
                        official_url=OFFICIAL_GO_URLS["GO_50_2023"],
                    ),
                    c_sri,
                )
            )

    # Dual Piping & Broadband CTI Duct (AMRUT 2.0 — G.O.Ms.No.49/2023)
    dual_piping_req = bldg.total_habitable_bua_sqm >= 10000.0 or (
        bldg.occupancy_category in ("RESIDENTIAL_APARTMENT", "GROUP_HOUSING") and bldg.dwelling_units_count >= 100
    )
    if dual_piping_req and not bldg.has_dual_piping_plan:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ENV-010",
                category="Environment, Cool Roof & AMRUT 2.0",
                title="AMRUT 2.0 Mandatory Dual Piping System (G.O.Ms.No.49/2023)",
                status="VIOLATION",
                severity="HIGH",
                required_value="Separate Potable & Non-Potable Greywater Plumbing Drawings",
                proposed_value="Dual piping plan missing",
                explanation="G.O.Ms.No.49 dt 31-03-2023 (Rule 15(g)) mandates Dual Piping for constructions >= 10,000 sq.m BUA or Group Housing >= 100 units.",
                remediation="Include Dual Piping schematic in Plumbing & Services sheet.",
                citation="G.O.Ms.No.49 dt 31-03-2023 Rule 15(g), Page 1",
                official_url=OFFICIAL_GO_URLS["GO_49_2023"],
            )
        )

    if bldg.occupancy_category != "INDIVIDUAL_RESIDENTIAL" and not bldg.has_broadband_cti_duct:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ENV-011",
                category="Environment, Cool Roof & AMRUT 2.0",
                title="Broadband Rooftop Zone & Common Telecom Duct (CTI — G.O.Ms.No.49/2023)",
                status="VIOLATION",
                severity="MEDIUM",
                required_value="CTI Telecom Room + Common Duct demarcated (Mandatory OC Gate)",
                proposed_value="CTI Telecom duct not shown",
                explanation="Rule 15(h) & Rule 26(m) mandate CTI common telecom ducts and rooftop broadband zone in multi-unit/commercial buildings.",
                citation="G.O.Ms.No.49 dt 31-03-2023 Pages 1-2",
                official_url=OFFICIAL_GO_URLS["GO_49_2023"],
            )
        )

    # Rainwater Harvesting Volume (>= 300 sq.m plot -> 6 m3 per 100 sq.m roof baseline, or Gazette amended!)
    rwh_mult, c_rwh = gaz_val("rwh_pit_cum_per_100sqm_roof", 6.0)
    if effective_gross_plot_sqm >= 300.0:
        roof_sqm = bldg.rooftop_area_sqm if bldg.rooftop_area_sqm is not None else bldg.plinth_ground_coverage_sqm
        req_rwh_cum = round(rwh_mult * (roof_sqm / 100.0), 2)
        if bldg.rwh_pit_volume_provided_cum + 0.1 < req_rwh_cum:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-ENV-020",
                        category="Environment, Cool Roof & AMRUT 2.0",
                        title="Rainwater Harvesting (RWH) Percolation Pit Volume Shortfall",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f">= {req_rwh_cum:.2f} m3 ({rwh_mult:.1f} m3 per 100 sq.m of {roof_sqm:.0f} sq.m roof)",
                        proposed_value=f"{bldg.rwh_pit_volume_provided_cum:.2f} m3 provided",
                        explanation=f"Active RWH percolation norm requires >= {rwh_mult:.1f} cubic meters per 100 sq.m of roof area on plots >= 300 sq.m.",
                        remediation=f"Add RWH percolation pit capacity of at least {(req_rwh_cum - bldg.rwh_pit_volume_provided_cum):.2f} m3.",
                        citation="G.O.Ms.No.168/2012 Rule 15(a)(vii) Page 20 & Annexure-VI Page 322",
                        page_ref="Pages 20, 322",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    ),
                    c_rwh,
                )
            )
        else:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-ENV-020",
                        category="Environment, Cool Roof & AMRUT 2.0",
                        title="Rainwater Harvesting (RWH) Percolation Capacity",
                        status="PASS",
                        severity="INFO",
                        required_value=f">= {req_rwh_cum:.2f} m3 ({rwh_mult:.1f} m3/100 sq.m)",
                        proposed_value=f"{bldg.rwh_pit_volume_provided_cum:.2f} m3",
                        explanation=f"RWH percolation volume meets {rwh_mult:.1f} m3 per 100 sq.m roof area norm.",
                        citation="G.O.Ms.No.168/2012 Annexure-VI, Page 322",
                        official_url=OFFICIAL_GO_URLS["GO_168_2012"],
                    ),
                    c_rwh,
                )
            )

    # Phase 2 Live e-Gazette Rule: On-Site Rooftop Solar PV Generation Quota (G.O.Ms.No. 101/2026)
    if (
        gaz_connected
        and "rooftop_solar_min_kwp_per_1000sqm_bua" in gaz_cards
        and bldg.occupancy_category != "INDIVIDUAL_RESIDENTIAL"
        and effective_gross_plot_sqm >= 1500.0
    ):
        solar_kwp_per_1000, c_sol = gaz_val("rooftop_solar_min_kwp_per_1000sqm_bua", 5.0)
        req_solar_kwp = round(solar_kwp_per_1000 * (bldg.total_habitable_bua_sqm / 1000.0), 2)
        if bldg.rooftop_solar_kwp_provided + 0.1 < req_solar_kwp:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-GAZ-SOLAR-001",
                        category="Environment, Cool Roof & AMRUT 2.0",
                        title=f"On-Site Rooftop Solar PV Capacity Shortfall ({solar_kwp_per_1000:g} kWp/1000 sq.m — Live e-Gazette)",
                        status="VIOLATION",
                        severity="HIGH",
                        required_value=f">= {req_solar_kwp:.1f} kWp ({solar_kwp_per_1000:g} kWp per 1,000 sq.m of {bldg.total_habitable_bua_sqm:.0f} sq.m BUA)",
                        proposed_value=f"{bldg.rooftop_solar_kwp_provided:.1f} kWp Rooftop Solar PV proposed",
                        explanation=(
                            f"Under newly scraped Telangana e-Gazette Order {c_sol['go_number']} ({c_sol['rule_clause']}), "
                            f"multi-unit/commercial/IT buildings on plots >=1500 sq.m must install >= {req_solar_kwp:.1f} kWp Rooftop Solar PV."
                        ),
                        remediation=f"Increase rooftop solar PV array capacity on Terrace Services Plan by {(req_solar_kwp - bldg.rooftop_solar_kwp_provided):.1f} kWp.",
                        citation=f"{c_sol['go_number']} dt {c_sol['issue_date']}",
                        official_url=c_sol.get("pdf_url"),
                    ),
                    c_sol,
                )
            )
        else:
            add_finding(
                apply_gazette_card(
                    RuleFinding(
                        rule_id="LOGIC-GAZ-SOLAR-001",
                        category="Environment, Cool Roof & AMRUT 2.0",
                        title=f"On-Site Rooftop Solar PV Quota Verified ({solar_kwp_per_1000:g} kWp/1000 sq.m — Live e-Gazette)",
                        status="PASS",
                        severity="INFO",
                        required_value=f">= {req_solar_kwp:.1f} kWp",
                        proposed_value=f"{bldg.rooftop_solar_kwp_provided:.1f} kWp",
                        explanation=f"Satisfies Telangana e-Gazette {c_sol['go_number']} decentralized rooftop solar PV quota.",
                        citation=f"{c_sol['go_number']} dt {c_sol['issue_date']}",
                        official_url=c_sol.get("pdf_url"),
                    ),
                    c_sol,
                )
            )

    # STP (>=10,000 sq.m G.O.135/2017), Solar + BG, ECBC, SEIAA EC (>=20,000 sq.m BUA)
    if (effective_gross_plot_sqm >= 10000.0 or bldg.total_habitable_bua_sqm >= 10000.0) and not bldg.has_stp_and_swm_plan:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ENV-022",
                category="Environment, Cool Roof & AMRUT 2.0",
                title="Mandatory Sewage Treatment Plant (STP) & Solid Waste Management (G.O.135/2017)",
                status="VIOLATION",
                severity="HIGH",
                required_value="On-site TGPCB-compliant STP + Solid Waste Segregation Facility",
                proposed_value="STP & SWM plan not included",
                explanation="G.O.Ms.No.135/2017 (Rule 15(c)) mandates an on-site STP and SWM facility for projects >= 10,000 sq.m.",
                citation="G.O.Ms.No.135 dt 12-05-2017, Page 1",
                official_url=OFFICIAL_GO_URLS["GO_135_2017"],
            )
        )

    solar_req = bldg.occupancy_category in ("HOTEL_HOSPITALITY", "HOSPITAL_NURSING_HOME") or (
        bldg.occupancy_category in ("RESIDENTIAL_APARTMENT", "GROUP_HOUSING") and bldg.dwelling_units_count >= 100
    )
    if solar_req and not bldg.has_solar_water_heating_and_bg:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ENV-023",
                category="Environment, Cool Roof & AMRUT 2.0",
                title="Solar Water Heating, Outdoor Solar Lighting & Bank Guarantee",
                status="VIOLATION",
                severity="MEDIUM",
                required_value="Solar Water Heating + Solar Common Lighting + Bank Guarantee",
                proposed_value="Missing solar specification / Bank Guarantee",
                explanation="Rule 15(a)(xi)-(xii) mandates solar water heating, solar outdoor lighting, water recycling & Bank Guarantee for Hotels, Hospitals, and Group Housing >= 100 units.",
                citation="G.O.Ms.No.168/2012 Rule 15(a)(xi)-(xii), Page 21",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    if is_comm_like and bldg.connected_electrical_load_kw >= 100.0 and not bldg.has_ecbc_certificate:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-ENV-025",
                category="Environment, Cool Roof & AMRUT 2.0",
                title="Telangana Energy Conservation Building Code (TS-ECBC) Certificate (G.O.30/2014)",
                status="MISSING_DOCUMENT",
                severity="MEDIUM",
                required_value="Empanelled Third-Party Assessor TS-ECBC Certificate (Load >= 100 kW)",
                proposed_value=f"Connected load {bldg.connected_electrical_load_kw:.0f} kW without ECBC certificate",
                explanation="G.O.Ms.No.30/2014 requires TS-ECBC envelope/HVAC/lighting compliance certification for commercial buildings with load >= 100 kW / 120 kVA.",
                citation="G.O.Ms.No.30 dt 28-01-2014",
                official_url=OFFICIAL_GO_URLS["GO_30_2014"],
            )
        )

    total_covered_bua_sqm = bldg.total_habitable_bua_sqm + bldg.provided_parking_area_sqm
    if total_covered_bua_sqm >= 20000.0 and "SEIAA_ENV_CLEARANCE" not in uploaded_set:
        add_finding(
            RuleFinding(
                rule_id="LOGIC-SITE-056",
                category="Environment, Cool Roof & AMRUT 2.0",
                title="SEIAA Prior Environmental Clearance (BUA >= 20,000 sq.m — EIA Notification)",
                status="MISSING_DOCUMENT",
                severity="CRITICAL",
                required_value=f"Prior SEIAA Environmental Clearance ({'Category B1' if total_covered_bua_sqm >= 150000 else 'Category B2'})",
                proposed_value=f"Total Covered BUA = {total_covered_bua_sqm:.0f} sq.m (EC not uploaded)",
                explanation="Rule 3(e) & EIA Notification 2006 mandate prior Environmental Clearance from SEIAA Telangana whenever total covered BUA >= 20,000 sq.m.",
                remediation="Obtain Prior Environmental Clearance (EC) on PARIVESH portal from SEIAA Telangana.",
                citation="G.O.Ms.No.168/2012 Rule 3(e) Pages 5-6 & G.O.Ms.No.143/2024 Page 1",
                official_url=OFFICIAL_GO_URLS["GO_168_2012"],
            )
        )

    if is_high_rise:
        add_escalation(
            "ESC-11",
            "High-Rise Building Committee Statutory Technical Recommendation (Rule 24)",
            f"Building height is {bldg.total_physical_height_m:.1f}m (>= 21.0m High-Rise). Under Rule 24 of G.O.Ms.No.168/2012, High-Rise proposals undergo High-Rise Building Committee scrutiny.",
            "High-Rise Building Committee (HMDA / Corporation CCP + Engineering + Fire)",
            "G.O.Ms.No.168/2012 Rule 24, Pages 26-27",
            f"High-Rise {total_upper_floors} floors ({bldg.total_physical_height_m:.1f} m)",
            "GO_168_2012",
        )

    # =========================================================================
    # MODULE 10: FEES, SHELTER FEE, IMPACT FEE, EIF (Rs.8/sq.ft) & 10% MORTGAGE
    # =========================================================================
    fee_items: List[FeeLineItem] = []

    if pathway == "INSTANT_REGISTRATION":
        fee_items.append(
            FeeLineItem(
                fee_code="FEE-INST-REG",
                label="Instant Registration Token Fee (<= 75 sq.yds & <= 7m)",
                amount_inr=1.0,
                formula_used="Statutory Rs. 1 flat registration fee (Zero permit/impact fee)",
                citation="G.O.Ms.No.62/2020 Page 2 & TG-bPASS Act Sec 7",
                official_url=OFFICIAL_GO_URLS["GO_62_2020"],
            )
        )
        init_scrutiny_inr = 1.0
    else:
        # Base Building Permit & Development Charges Estimate (Parking floors 100% exempt under Rule 19(c)!)
        base_rate_sqm = 165.0 if in_cure else 110.0
        if is_comm_like:
            base_rate_sqm *= 1.5
        base_permit_fee = round(bldg.total_habitable_bua_sqm * base_rate_sqm, 2)
        fee_items.append(
            FeeLineItem(
                fee_code="FEE-PERMIT-BASE",
                label="Building Permit & Betterment Charges (Parking Floors 100% Exempt u/r 19(c))",
                amount_inr=base_permit_fee,
                formula_used=f"{bldg.total_habitable_bua_sqm:.1f} sq.m habitable BUA x Rs. {base_rate_sqm:.0f}/sq.m (0 on {bldg.provided_parking_area_sqm:.0f} sq.m parking)",
                citation="G.O.Ms.No.168/2012 Rule 19(c) Page 24 & G.O.Ms.No.45/2026 Page 2",
                official_url=OFFICIAL_GO_URLS["GO_45_2026"],
            )
        )
        init_scrutiny_inr = round(min(0.02 * base_permit_fee, 10000.0), 2)

        # Shelter Fee (Rule 11 substituted by G.O.Ms.No.7/2016 Amend-12 — CONF-13!)
        if (
            bldg.occupancy_category in ("RESIDENTIAL_APARTMENT", "GROUP_HOUSING") or bldg.is_group_development_scheme
        ) and effective_gross_plot_sqm > 3000.0:
            s_rate = 750.0 if in_cure else 400.0
            shelter_fee = round(0.20 * effective_gross_plot_sqm * s_rate, 2)
            fee_items.append(
                FeeLineItem(
                    fee_code="FEE-SHELTER",
                    label="Shelter Fee (Replacing 20% Physical EWS Land Reservation — G.O.7/2016)",
                    amount_inr=shelter_fee,
                    formula_used=f"20% x {effective_gross_plot_sqm:.1f} sq.m site x Rs. {s_rate:.0f}/sq.m",
                    citation="G.O.Ms.No.7/2016 Amendment-12, Page 4 (CONF-13)",
                    official_url=OFFICIAL_GO_URLS["GO_7_2016"],
                )
            )

        # City-Level Infrastructure Impact Fee (Table-VI substituted by G.O.7/2016 Amend-19 — CONF-15!)
        if not is_ind_like and effective_ht_for_table > 15.0:
            bua_15_to_17 = bldg.bua_gt_15m_to_17_floors_sqm
            bua_gt_17 = bldg.bua_above_17_floors_sqm
            if bua_15_to_17 == 0 and bua_gt_17 == 0:
                above_15_frac = max((effective_ht_for_table - 15.0) / max(effective_ht_for_table, 1.0), 0.0)
                above_15_bua = bldg.total_habitable_bua_sqm * above_15_frac
                if total_upper_floors > 17:
                    gt17_frac = (total_upper_floors - 17) / max(total_upper_floors - 5, 1)
                    bua_gt_17 = round(above_15_bua * min(max(gt17_frac, 0.25), 0.8), 2)
                    bua_15_to_17 = round(max(above_15_bua - bua_gt_17, 0.0), 2)
                else:
                    bua_15_to_17 = round(above_15_bua, 2)

            r_tier1 = (1000.0 if is_comm_like else 500.0) if in_cure else (500.0 if is_comm_like else 250.0)
            r_tier2 = (1500.0 if is_comm_like else 750.0) if in_cure else (1000.0 if is_comm_like else 500.0)
            orr_mult = 1.25 if plot.in_orrgc_1km_belt else 1.0
            impact_fee = round((bua_15_to_17 * r_tier1 + bua_gt_17 * r_tier2) * orr_mult, 2)
            fee_items.append(
                FeeLineItem(
                    fee_code="FEE-CITY-IMPACT",
                    label="City-Level Infrastructure Impact Fee (First 15m Exempt — G.O.7/2016 Table-VI)",
                    amount_inr=impact_fee,
                    formula_used=(
                        f"({bua_15_to_17:.0f} sq.m x Rs.{r_tier1:.0f} + {bua_gt_17:.0f} sq.m x Rs.{r_tier2:.0f})"
                        + (f" x {orr_mult} ORRGC multiplier" if plot.in_orrgc_1km_belt else "")
                    ),
                    citation="G.O.Ms.No.7/2016 Amendment-19 Page 6 (Slashed from 2012 Rs.3000-5000/sq.m)",
                    official_url=OFFICIAL_GO_URLS["GO_7_2016"],
                )
            )

        # Revised Environmental Impact Fee @ Rs. 8/sq.ft (G.O.Ms.No.17 dt 23-07-2025 — CONF-14!)
        total_bua_sqft = bldg.total_habitable_bua_sqm * 10.7639
        if total_bua_sqft > 10000.0:
            eif_inr = round(total_bua_sqft * 8.0, 2)
            fee_items.append(
                FeeLineItem(
                    fee_code="FEE-EIF-2025",
                    label="Environmental Impact Fee (Revised @ Rs. 8/sq.ft — G.O.Ms.No.17/2025)",
                    amount_inr=eif_inr,
                    formula_used=f"{total_bua_sqft:,.0f} sq.ft x Rs. 8.00/sq.ft (Superseded Rs. 3/sq.ft of G.O.34/2015)",
                    citation="G.O.Ms.No.17, Ind & Comm (Mines-I) dt 23-07-2025, Page 1",
                    official_url=OFFICIAL_GO_URLS["GO_17_2025"],
                )
            )
            add_finding(
                RuleFinding(
                    rule_id="LOGIC-FEE-005",
                    category="Statutory Fees, Mortgage & OC",
                    title="Environmental Impact Fee Rate Revision (Rs.3/sq.ft -> Rs.8/sq.ft)",
                    status="CONFLICT_RESOLVED",
                    severity="INFO",
                    required_value=f"Rs. {eif_inr:,.0f} @ Rs. 8.00/sq.ft (G.O.Ms.No.17 dt 23-07-2025)",
                    proposed_value=f"{total_bua_sqft:,.0f} sq.ft (> 10,000 sq.ft trigger)",
                    explanation="TG-bPASS archive still lists G.O.34/2015 (@ Rs.3/sq.ft); G.O.Ms.No.17 (23-07-2025) enhanced EIF to Rs.8.00/sq.ft.",
                    citation="G.O.Ms.No.17 dt 23-07-2025 Page 1",
                    official_url=OFFICIAL_GO_URLS["GO_17_2025"],
                    conflict_id="CONF-14",
                )
            )

        # 1% BOCW Labour Welfare Cess
        labour_cess = round(0.01 * bldg.estimated_construction_cost_inr, 2)
        fee_items.append(
            FeeLineItem(
                fee_code="FEE-LABOUR-CESS",
                label="1% Building & Other Construction Workers (BOCW) Welfare Cess",
                amount_inr=labour_cess,
                formula_used=f"1.0% x Rs. {bldg.estimated_construction_cost_inr:,.0f} estimated cost",
                citation="BOCW Welfare Cess Act 1996 & G.O.Ms.No.111 LET&F",
            )
        )

    total_fees_inr = round(sum(i.amount_inr for i in fee_items), 2)

    # 10% BUA Mortgage, Validity & OC Category (G.O.62/2020 — CONF-16 & CONF-17)
    mort_exempt = (
        bldg.occupancy_category == "INDIVIDUAL_RESIDENTIAL"
        and effective_gross_plot_sqm <= 200.0
        and bldg.total_physical_height_m <= 7.0
    )
    mortgage_bua_sqm = 0.0 if mort_exempt else round(0.10 * bldg.total_habitable_bua_sqm, 2)
    mort_note = (
        "EXEMPT from 10% BUA Mortgage & OC (Individual Residential <= 200 sq.m & <= 7.0m per G.O.Ms.No.62/2020)"
        if mort_exempt
        else f"Mandatory Registered/Notarized Mortgage of 10% BUA ({mortgage_bua_sqm:.2f} sq.m) locked in Sec 22-A Watch Register until OC."
    )
    validity_yrs = 5 if (is_high_rise or bldg.is_group_development_scheme) else 3
    if mort_exempt:
        oc_cat = "OC Exempted (<= 200 sq.m & <= 7.0m Ind. Residential — G.O.Ms.No.62/2020)"
    elif bldg.occupancy_category == "INDIVIDUAL_RESIDENTIAL" and effective_gross_plot_sqm < 500.0 and not is_high_rise:
        oc_cat = "Online Self-Certified Instant OC Attested by LTP (200-500 sq.m Ind. Res — G.O.Ms.No.62/2020)"
    else:
        oc_cat = "Mandatory Inspected Occupancy Certificate (15-21 Days SLA; Cool Roof + CTI + Fire Final NOC Gates)"

    fees_summary = FeeAndMortgageSummary(
        items=fee_items,
        total_estimated_statutory_charges_inr=total_fees_inr,
        initial_scrutiny_fee_payable_now_inr=init_scrutiny_inr,
        mandatory_tdr_total_sqm=mandatory_tdr_total_sqm,
        mandatory_tdr_at_permit_sqm=mandatory_tdr_permit_sqm,
        mandatory_tdr_before_oc_sqm=mandatory_tdr_oc_sqm,
        mortgage_required=not mort_exempt,
        mortgage_bua_sqm=mortgage_bua_sqm,
        mortgage_rule_note=mort_note,
        permit_validity_years=validity_yrs,
        commencement_deadline_months=6,
        oc_category=oc_cat,
    )

    # =========================================================================
    # MODULE 11: DYNAMIC PROJECT-SPECIFIC DOCUMENT CHECKLIST (LOGIC-DOC-001..025)
    # =========================================================================
    checklist: List[DocumentChecklistItem] = [
        DocumentChecklistItem(
            doc_code="DOC-01",
            document_name="Registered Sale Deed / Title Deed",
            group="Group A — Ownership & Revenue",
            mandatory=True,
            trigger_reason="Universal statutory ownership proof (GPA/Agreement of Sale rejected)",
            uploaded="REGISTERED_SALE_DEED" in uploaded_set,
            citation="BuildNow Checklist A & G.O.131/2020 Rule 6(a)",
        ),
        DocumentChecklistItem(
            doc_code="DOC-02",
            document_name="Link Documents (13-Year Ownership Chain)",
            group="Group A — Ownership & Revenue",
            mandatory=True,
            trigger_reason="Establishes title continuity & pre-26-08-2020 cut-off if unapproved",
            uploaded="LINK_DOCUMENTS" in uploaded_set,
            citation="BuildNow Checklist A",
        ),
        DocumentChecklistItem(
            doc_code="DOC-03",
            document_name="Encumbrance Certificate (EC)",
            group="Group A — Ownership & Revenue",
            mandatory=True,
            trigger_reason="Mandatory for all BuildNow submissions",
            uploaded="ENCUMBRANCE_CERTIFICATE" in uploaded_set,
            citation="BuildNow Official FAQ Line 335",
        ),
        DocumentChecklistItem(
            doc_code="DOC-04",
            document_name="Geo-Tagged Front Site Photograph",
            group="Group A — Ownership & Revenue",
            mandatory=True,
            trigger_reason="Verifies existing site state & abutting road condition",
            uploaded="SITE_PHOTOGRAPH" in uploaded_set,
            citation="G.O.Ms.No.62/2020 Page 2",
        ),
    ]

    if plot.layout_status == "APPROVED_LAYOUT":
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-07",
                document_name="Approved Layout Plan Copy & Proceeding (HMDA/HUDA/DTCP)",
                group="Group B — Layout & Land Status",
                mandatory=True,
                trigger_reason="Plot declared in Approved Layout",
                uploaded="APPROVED_LAYOUT_COPY" in uploaded_set,
                citation="BuildNow Checklist B",
            )
        )
    elif plot.layout_status in ("LRS_REGULARIZED", "UNAPPROVED_PLOT"):
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-08",
                document_name="LRS Regularization Proceeding / Pre-26-08-2020 Link Deed",
                group="Group B — Layout & Land Status",
                mandatory=True,
                trigger_reason="Plot in LRS / Unapproved Layout category",
                uploaded="LRS_PROCEEDING" in uploaded_set,
                citation="G.O.Ms.No.131/2020",
            )
        )

    if pathway == "SINGLE_WINDOW":
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-14",
                document_name="Pre-DCR / BuildNow DMV Architectural Plan PDF & CAD Drawing",
                group="Group C — Technical & Structural",
                mandatory=True,
                trigger_reason="Single-Window Technical Scrutiny Pathway",
                uploaded="ARCHITECTURAL_PLAN_PDF" in uploaded_set,
                citation="BuildNow Plugin Guide v6.3.0",
            )
        )
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-15",
                document_name="Rule 25 Demolition & 10% BUA Mortgage Notarized Affidavits",
                group="Group C — Technical & Structural",
                mandatory=not mort_exempt,
                trigger_reason="Mandatory before release of Single-Window Building Sanction",
                uploaded="SINGLE_WINDOW_UNDERTAKINGS" in uploaded_set,
                citation="G.O.Ms.No.168/2012 Rule 25, Page 27",
            )
        )

    if bldg.total_physical_height_m > 10.0:
        for code, nm, tag in [
            ("DOC-16A", "Geotechnical / Soil Investigation Report (SBC)", "SOIL_TEST_REPORT"),
            ("DOC-16B", "Certified Structural Design & Drawings (Digitized LTP)", "STRUCTURAL_DESIGN_CERT"),
            ("DOC-16F", "Contractor's All Risks (CAR) Construction Insurance Policy", "CAR_INSURANCE_POLICY"),
        ]:
            checklist.append(
                DocumentChecklistItem(
                    doc_code=code,
                    document_name=nm,
                    group="Group C — Technical & Structural",
                    mandatory=True,
                    trigger_reason=f"Building height {bldg.total_physical_height_m:.1f}m > 10.0m (Rule 5(f)(xviii))",
                    uploaded=tag in uploaded_set,
                    citation="G.O.Ms.No.168/2012 Rule 5(f)(xviii), Pages 11-12",
                )
            )

    if bldg.uses_tdr or mandatory_tdr_total_sqm > 0:
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-20",
                document_name="TDR Digital Certificate Token & Rs.100 Stamp Utilization Agreement",
                group="Group C — Technical & Structural",
                mandatory=True,
                trigger_reason="TDR utilization / Mandatory High-Rise TDR > 10 floors (G.O.95/2026)",
                uploaded="TDR_CERTIFICATE" in uploaded_set or bldg.tdr_submitted_at_permit_sqm >= mandatory_tdr_permit_sqm > 0,
                citation="G.O.Ms.No.95/2026 Clause 5(vi) & Rule 17(e)",
            )
        )

    if fire_noc_needed:
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-21",
                document_name="Provisional Fire NOC / Certified Fire Consultant Drawings",
                group="Group D — External Statutory NOCs",
                mandatory=True,
                trigger_reason=f"Fire NOC threshold triggered ({bldg.occupancy_category} @ {bldg.total_physical_height_m:.1f}m)",
                uploaded="PROVISIONAL_FIRE_NOC" in uploaded_set,
                sla_days="14 Days",
                citation="TGFD Rc.No. 3455/MSB/2026 dt 07-10-2026",
            )
        )

    if plot.in_aai_cczm_zone or bldg.total_physical_height_m > 18.0:
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-22",
                document_name="AAI Height Clearance NOC / CCZM Elevation Verification",
                group="Group D — External Statutory NOCs",
                mandatory=top_amsl > plot.cczm_permissible_top_amsl_m,
                trigger_reason="Height > 18.0m or within AAI CCZM zone",
                uploaded="AAI_HEIGHT_NOC" in uploaded_set or top_amsl <= plot.cczm_permissible_top_amsl_m,
                sla_days="Instant (CCZM) / NOCAS",
                citation="G.O.Ms.No.168/2012 Rule 3(d)",
            )
        )

    if plot.abuts_water_body:
        waived_irr = in_cure and plot.water_body_final_ftl_notified and bldg.uses_tdr
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-23",
                document_name="Revenue & Irrigation Dept FTL / Buffer NOC" + (" (Irrigation Waived per G.O.16/2026 Final FTL)" if waived_irr else ""),
                group="Group D — External Statutory NOCs",
                mandatory=not waived_irr,
                trigger_reason=f"Plot abuts {plot.water_body_type}",
                uploaded="IRRIGATION_REVENUE_FTL_NOC" in uploaded_set or waived_irr,
                sla_days="10 Days",
                citation="G.O.Ms.No.168/2012 Rule 3(a) & G.O.Ms.No.16/2026 Page 3",
            )
        )

    if total_covered_bua_sqm >= 20000.0:
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-24",
                document_name="SEIAA Telangana Prior Environmental Clearance (EC)",
                group="Group D — External Statutory NOCs",
                mandatory=True,
                trigger_reason=f"Total covered BUA {total_covered_bua_sqm:.0f} sq.m >= 20,000 sq.m",
                uploaded="SEIAA_ENV_CLEARANCE" in uploaded_set,
                citation="G.O.Ms.No.168/2012 Rule 3(e) & EIA Notification 2006",
            )
        )

    if bldg.occupancy_category == "MULTIPLEX_COMPLEX":
        checklist.append(
            DocumentChecklistItem(
                doc_code="DOC-25",
                document_name="Commissioner of Police (Traffic) NOC & Traffic Impact Study",
                group="Group D — External Statutory NOCs",
                mandatory=True,
                trigger_reason="Multiplex Complex typology",
                uploaded="TRAFFIC_POLICE_NOC" in uploaded_set,
                sla_days="10 Days",
                citation="G.O.Ms.No.486/2007",
            )
        )

    # =========================================================================
    # OVERALL VERDICT, COUNTS, SCORE & VISUAL 2D GEOMETRY
    # =========================================================================
    counts = {
        "total_checks": len(findings),
        "passed": sum(1 for f in findings if f.status == "PASS"),
        "conflicts_resolved": sum(1 for f in findings if f.status == "CONFLICT_RESOLVED" or f.conflict_id),
        "violations": sum(1 for f in findings if f.status == "VIOLATION"),
        "hard_rejects": sum(1 for f in findings if f.status == "HARD_REJECT"),
        "missing_documents": sum(1 for f in findings if f.status == "MISSING_DOCUMENT")
        + sum(1 for d in checklist if d.mandatory and not d.uploaded),
        "officer_reviews": len(escalations),
    }

    # Note: High-Rise ESC-11 alone is a standard procedural committee routing, whereas non-ESC-11 escalations are edge-case blockers
    non_routine_escalations = [e for e in escalations if e.escalation_code != "ESC-11"]

    if counts["hard_rejects"] > 0:
        verdict = "REJECTED_PRE_SCRUTINY"
        headline = f"Statutorily Non-Permissible ({counts['hard_rejects']} Hard Prohibition(s) & {counts['violations']} Violation(s) Detected)"
    elif len(non_routine_escalations) > 0 and counts["violations"] == 0:
        verdict = "NEEDS_OFFICER_REVIEW"
        headline = f"Escalated for Statutory Officer Review ({len(non_routine_escalations)} Uncovered / Ambiguous Condition(s) — Zero AI Guessing)"
    elif counts["violations"] > 0:
        verdict = "REJECTED_PRE_SCRUTINY"
        headline = f"Will Face Shortfall / Rejection ({counts['violations']} Rule Violation(s) & {counts['missing_documents']} Missing Doc/NOC(s))"
    elif counts["missing_documents"] > 0:
        verdict = "CONDITIONAL_SHORTFALL"
        headline = f"Geometrically Compliant — Pending {counts['missing_documents']} Mandatory Document / NOC Upload(s)"
    else:
        verdict = "READY_FOR_SUBMISSION"
        headline = "100% Pre-Scrutiny Compliant — Ready for BuildNow Submission"

    penalty = (
        counts["hard_rejects"] * 45
        + counts["violations"] * 16
        + counts["missing_documents"] * 8
        + len(non_routine_escalations) * 10
    )
    score_pct = max(5 if counts["hard_rejects"] > 0 else 15, min(100, 100 - penalty))
    if verdict == "READY_FOR_SUBMISSION":
        score_pct = 100

    rw_depth_m = round(plot.road_widening_surrender_sqm / max(plot.plot_width_m, 1.0), 2)
    site_lat, site_lng = resolve_site_lat_lng(
        plot.latitude, plot.longitude, plot.locality, plot.revenue_village, plot.mandal
    )
    polys = compute_site_polygons_latlng(
        center_lat=site_lat,
        center_lng=site_lng,
        plot_width_m=plot.plot_width_m,
        plot_depth_m=plot.plot_depth_m,
        road_widening_depth_m=rw_depth_m,
        req_front_m=req_front_m,
        req_rear_m=req_rear_m,
        req_side1_m=req_side_m,
        req_side2_m=req_side_m,
        prop_front_m=bldg.front_setback_m,
        prop_rear_m=bldg.rear_setback_m,
        prop_side1_m=bldg.side1_setback_m,
        prop_side2_m=bldg.side2_setback_m,
    )
    visual_geom = VisualMapGeometry(
        latitude=site_lat,
        longitude=site_lng,
        locality_name=plot.locality or plot.revenue_village or "Hyderabad",
        plot_corners_latlng=polys["plot_corners"],
        road_widening_corners_latlng=polys["road_widening_corners"],
        req_envelope_corners_latlng=polys["req_envelope_corners"],
        building_corners_latlng=polys["building_corners"],
        above_ground_floors=bldg.above_ground_habitable_floors,
        has_stilt=bldg.has_stilt_floor,
        has_podium=bldg.has_podium_parking,
        podium_floors=bldg.podium_floors_count,
        plot_width_m=plot.plot_width_m,
        plot_depth_m=plot.plot_depth_m,
        road_width_m=effective_road_m,
        road_widening_depth_m=rw_depth_m,
        corner_splay_m=req_splay_m if plot.is_corner_plot else 0.0,
        water_body_type=plot.water_body_type,
        required_water_buffer_m=req_water_buffer_m,
        provided_water_buffer_m=plot.water_buffer_provided_m,
        req_front_setback_m=req_front_m,
        req_rear_setback_m=req_rear_m,
        req_side1_setback_m=req_side_m,
        req_side2_setback_m=req_side_m,
        prop_front_setback_m=bldg.front_setback_m,
        prop_rear_setback_m=bldg.rear_setback_m,
        prop_side1_setback_m=bldg.side1_setback_m,
        prop_side2_setback_m=bldg.side2_setback_m,
        proposed_height_m=bldg.total_physical_height_m,
        permissible_height_cap_m=permissible_special_height_cap_m,
        front_ok=front_ok,
        rear_ok=rear_ok and buffer_non_overlap_ok,
        side1_ok=side1_ok,
        side2_ok=side2_ok,
        buffer_ok=(plot.water_buffer_provided_m + 1e-6 >= req_water_buffer_m) and not plot.overlaps_ftl_or_mfl_bed and buffer_non_overlap_ok,
    )

    jur_summary = JurisdictionSummary(
        municipal_corporation_or_area=corp_label,
        cure_zone=resolved_zone,
        planning_authority=planning_authority,
        sanctioning_authority=sanctioning_authority,
        master_plan_governing=master_plan_name,
        approval_pathway=pathway,
        pathway_label=pathway_label,
        statutory_sla_days=sla_days,
        is_high_rise=is_high_rise,
        statutory_road_width_m=effective_road_m,
        effective_gross_plot_sqm=effective_gross_plot_sqm,
        net_plot_area_sqm=net_plot_sqm,
        effective_height_for_setback_table_m=effective_ht_for_table,
        setback_table_applied=setback_table_label,
    )

    if preserve_exact_id and plot.application_id:
        rid = plot.application_id
    else:
        base_id = plot.application_id or f"NS-HYD-{datetime.now().strftime('%Y%m%d')}"
        rid = f"{base_id}-{uuid.uuid4().hex.upper()}"

    return ComplianceReport(
        report_id=rid,
        generated_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        project_title=plot.project_title,
        applicant_name=plot.applicant_name,
        overall_verdict=verdict,
        verdict_headline=headline,
        readiness_score_pct=score_pct,
        counts=counts,
        jurisdiction=jur_summary,
        visual_geometry=visual_geom,
        findings=findings,
        conflicts_resolved=conflicts,
        cross_doc_audit=cross_doc_audit,
        document_checklist=checklist,
        fees_and_mortgage=fees_summary,
        officer_escalations=escalations,
        extracted_provenance=req.extracted_provenance,
        gazette_sync_active=gaz_connected,
        active_gazette_gos=active_gazette_gos,
        input_snapshot=req,
    )
