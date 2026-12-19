from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class ProvenanceField(BaseModel):
    field_name: str
    value: Any
    unit: Optional[str] = None
    source_document: str
    page_number: int = 1
    confidence: float = 0.95
    snippet: str = ""


class CrossDocValues(BaseModel):
    # Sale Deed extracted attributes
    sale_deed_owner_name: Optional[str] = None
    sale_deed_survey_no: Optional[str] = None
    sale_deed_locality: Optional[str] = None
    sale_deed_plot_area_sqm: Optional[float] = None
    sale_deed_road_width_m: Optional[float] = None
    sale_deed_road_width_ft: Optional[float] = None
    sale_deed_registration_date: Optional[str] = None  # YYYY-MM-DD
    has_registered_sale_deed: bool = True
    has_agreement_of_sale_or_gpa_only: bool = False

    # Survey / Site Sketch extracted attributes
    survey_plan_survey_no: Optional[str] = None
    survey_plan_measured_area_sqm: Optional[float] = None
    survey_plan_road_width_m: Optional[float] = None

    # Architectural Plan extracted attributes
    arch_plan_survey_no: Optional[str] = None
    arch_plan_gross_plot_area_sqm: Optional[float] = None
    arch_plan_net_plot_area_sqm: Optional[float] = None
    arch_plan_claimed_parking_sqm: Optional[float] = None
    arch_plan_computed_net_parking_sqm: Optional[float] = None
    arch_plan_section_total_height_m: Optional[float] = None
    arch_plan_floor_heights_sum_m: Optional[float] = None
    lowest_ocr_confidence: float = 0.96
    architect_confirmed_low_ocr: bool = True


class PlotAndSiteInput(BaseModel):
    application_id: Optional[str] = None
    project_title: str = "Proposed Building Construction"
    applicant_name: str = "Sri K. Srinivas Rao"
    owner_name: Optional[str] = None
    application_date: str = "2026-12-18"
    application_type: Literal["BUILDING_PERMISSION", "LAYOUT_APPROVAL"] = "BUILDING_PERMISSION"

    # Location & Jurisdiction
    district: str = "Hyderabad"
    mandal: str = "Serilingampally"
    revenue_village: str = "Gachibowli"
    locality: str = "Gachibowli"
    cure_zone: Optional[str] = None  # Auto-resolved if None, or explicit e.g. "Serilingampally Zone"
    in_cure_region: Optional[bool] = None
    in_hmda_region: bool = True
    jurisdiction_boundary_ambiguous: bool = False
    survey_no: str = "Sy.No. 124/A"
    plot_no: str = "Plot No. 18"
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    # Master Plan & Zoning
    master_plan_zone: Literal[
        "CORE_RESIDENTIAL",
        "CORE_COMMERCIAL",
        "TOD_ZONE",
        "PUBLIC_SEMI_PUBLIC",
        "R1_CONTIGUOUS_URBAN",
        "R2_URBAN_NODES",
        "R3_URBAN_CENTERS",
        "R4_GRAMAKANTAM_300M",
        "PERI_URBAN",
        "COMMERCIAL",
        "MANUFACTURING_INDUSTRIAL",
        "MULTIPLE_USE",
        "RECREATION_OPEN_SPACE",
        "CONSERVATION_AGRICULTURE",
        "WATER_BODY_PROTECTED",
        "BIO_CONSERVATION_GO111",
    ] = "R1_CONTIGUOUS_URBAN"
    in_erstwhile_mch_core: bool = False
    in_orrgc_1km_belt: bool = False
    abuts_orr_directly: bool = False
    abuts_notified_commercial_road: bool = False
    has_prior_approved_layout_or_clu: bool = True
    in_annexure_i_congested_area: bool = False
    in_annexure_ii_prohibited_highrise: bool = False
    in_skyscraper_zone: bool = False
    is_dedicated_park_or_open_space: bool = False

    # Plot Geometry & Layout Status
    gross_plot_area_sqm: float = 500.0
    road_widening_surrender_sqm: float = 0.0
    will_surrender_road_widening_free: bool = True
    corner_splay_provided_m: float = 0.0
    net_plot_area_sqm: Optional[float] = None
    plot_width_m: float = 20.0
    plot_depth_m: float = 25.0
    plot_polygon_shape: Literal["RECTANGULAR", "REGULAR_4_SIDED", "IRREGULAR_MULTI_SEGMENT", "ACUTE_TRIANGULAR"] = "RECTANGULAR"
    natural_terrain_slope_pct: float = 2.0
    has_rock_formation_grading: bool = False

    layout_status: Literal[
        "APPROVED_LAYOUT",
        "LRS_REGULARIZED",
        "GRAMAKANTAM_ABADI",
        "PRIOR_APPROVED_BUILDING_RECONSTRUCTION",
        "UNAPPROVED_PLOT",
    ] = "APPROVED_LAYOUT"
    registered_sale_deed_date: str = "2018-06-15"
    has_lrs_fee_paid: bool = False
    sro_basic_value_inr_per_sqyd: float = 45000.0

    # Approach Road
    road_width_value: float = 40.0
    road_width_unit: Literal["FT", "M"] = "FT"
    proposed_masterplan_road_width_m: Optional[float] = None
    abutting_roads_count: int = 1
    is_corner_plot: bool = False
    approach_road_surface: Literal["BT", "CC", "WBM_GRAVEL", "EARTHEN"] = "BT"
    provides_7m_service_road: bool = True

    # Special Site Constraints (Rule 3)
    abuts_water_body: bool = False
    overlaps_ftl_or_mfl_bed: bool = False
    water_body_type: Literal["NONE", "RIVER", "LAKE_10HA_PLUS", "LAKE_BELOW_10HA", "NALA_GT_10M", "NALA_LE_10M"] = "NONE"
    water_body_final_ftl_notified: bool = True
    water_body_preliminary_disputed: bool = False
    distance_from_water_body_ftl_to_building_m: Optional[float] = None
    water_buffer_provided_m: float = 0.0
    distance_from_osmansagar_conduit_ft: Optional[float] = None
    near_major_hmwssb_pipeline: bool = False

    # Banjara / Jubilee Hills Special Regime
    in_banjara_or_jubilee_hills_ward8: bool = False
    banjara_jubilee_subzone: Literal[
        "NONE",
        "GENERAL_WARD8_BLK_1_2_3",
        "JUBILEE_HILLS_CHBS_OR_PRASHASAN_NAGAR",
        "BANJARA_RD_1_2_3_OR_JUBILEE_RD_36",
        "ABUTTING_KBR_PARK_ROAD",
    ] = "NONE"

    # Aviation, Defense, Heritage, Religious, Utilities
    distance_from_rgia_airport_m: Optional[float] = None
    distance_from_military_airport_m: Optional[float] = None
    in_hakimpet_air_funnel: bool = False
    hakimpet_funnel_distance_km: Optional[float] = None
    in_aai_cczm_zone: bool = False
    site_ground_elevation_amsl_m: float = 540.0
    cczm_permissible_top_amsl_m: float = 680.0
    in_rci_drdl_1500m_zone: bool = False
    in_rci_drdl_120m_link_road_row: bool = False
    distance_from_defense_boundary_m: Optional[float] = None
    distance_from_railway_boundary_m: Optional[float] = None
    has_ht_line_crossing: bool = False
    ht_clearance_m: float = 5.0
    has_lt_line_adjacent: bool = False
    lt_clearance_m: float = 2.5
    near_oil_or_gas_pipeline: bool = False
    distance_from_asi_monument_m: Optional[float] = None
    in_heritage_precinct: bool = False
    distance_from_notified_religious_m: Optional[float] = None


class BuildingProposalInput(BaseModel):
    # Occupancy & Typology
    occupancy_category: Literal[
        "INDIVIDUAL_RESIDENTIAL",
        "RESIDENTIAL_APARTMENT",
        "GROUP_HOUSING",
        "COMMERCIAL_OFFICE",
        "RETAIL_SHOPPING_MALL",
        "HOTEL_HOSPITALITY",
        "HOSPITAL_NURSING_HOME",
        "SCHOOL_EDUCATIONAL",
        "COLLEGE_HIGHER_ED",
        "MULTIPLEX_COMPLEX",
        "FUNCTION_HALL_AUDITORIUM",
        "IT_ITES_COMPLEX",
        "STANDALONE_INDUSTRY",
        "FLATTED_INDUSTRY",
        "HOSTEL_DORMITORY",
        "MIXED_USE",
        "NOVEL_UNLISTED_USE",
    ] = "RESIDENTIAL_APARTMENT"
    novel_use_description: Optional[str] = None
    is_group_development_scheme: bool = False
    dwelling_units_count: int = 20
    hospital_beds_count: int = 0
    multiplex_screens_count: int = 0
    multiplex_has_hotel_in_same_block: bool = False

    # Heights & Floors
    num_cellars: int = 1
    has_stilt_floor: bool = True
    stilt_height_m: float = 2.75
    entire_stilt_for_parking: bool = True
    stilt_watchman_wc_sqm: float = 18.0
    has_podium_parking: bool = False
    num_podium_blocks: int = 1
    podium_floors_count: int = 0
    podium_height_m: float = 0.0
    podium_setback_all_round_m: float = 7.0
    tower_stepback_from_podium_edge_m: float = 3.0
    podium_transitional_pct: float = 1.5
    podium_services_pct: float = 6.0
    has_front_compound_wall_on_podium: bool = False

    above_ground_habitable_floors: int = 5  # Excl stilt/cellar, or total upper floors
    total_above_ground_floors_incl_podium: Optional[int] = None
    height_excl_stilt_or_podium_m: float = 15.0
    total_physical_height_m: float = 17.75
    building_length_m: float = 28.0

    # Built-Up Areas & FSI
    plinth_ground_coverage_sqm: float = 220.0
    total_habitable_bua_sqm: float = 1100.0
    commercial_component_bua_sqm: float = 0.0
    residential_component_bua_sqm: float = 1100.0
    bua_up_to_15m_sqm: float = 1100.0
    bua_gt_15m_to_17_floors_sqm: float = 0.0
    bua_above_17_floors_sqm: float = 0.0
    bua_floors_11_to_20_sqm: float = 0.0
    bua_above_20_floors_sqm: float = 0.0

    # Setbacks & Open Spaces Provided
    front_setback_m: float = 3.0
    rear_setback_m: float = 3.5
    side1_setback_m: float = 3.5
    side2_setback_m: float = 3.5
    claims_setback_transfer: bool = False
    chajja_projection_m: float = 0.55
    balcony_projection_into_setback_m: float = 0.0
    balcony_min_height_from_ground_m: float = 6.0
    front_greenery_strip_m: float = 1.0
    peripheral_greenery_strip_m: float = 1.0
    tot_lot_area_sqm: float = 30.0
    tot_lot_min_width_m: float = 3.2
    has_transformer_3x3m_space: bool = True

    # Parking, Cellars & Ramps
    provided_parking_area_sqm: float = 350.0
    visitors_parking_area_sqm: float = 35.0
    visitors_parking_in_front_setback: bool = False
    cellar_setback_from_boundary_m: float = 2.0
    cellar_ventilation_pct: float = 3.0
    cellar_utilities_pct: float = 8.0
    basement_transformer_type: Literal["NONE", "DRY_TYPE", "OIL_FILLED"] = "DRY_TYPE"
    num_vehicular_ramps: int = 2
    min_ramp_width_m: float = 3.6
    ramp_slope_denominator: float = 8.5  # e.g. 8.5 means 1:8.5 <= 1:8
    ramp_in_front_setback: bool = False
    driveway_width_m: float = 4.5
    has_ev_charging_provision: bool = True
    ev_charging_bays_pct_provided: float = 12.0

    # TDR
    uses_tdr: bool = False
    tdr_additional_floors_claimed: int = 0
    uses_tdr_10pct_setback_relaxation: bool = False
    tdr_submitted_at_permit_sqm: float = 0.0
    tdr_planned_before_oc_sqm: float = 0.0
    surrenders_bulk_lake_land_gt_1_acre: bool = False

    # Fire, NBC & Accessibility
    has_fire_escape_stair_and_lift: bool = True
    has_fire_command_centre_and_tower: bool = False
    staircase_width_m: float = 1.5
    max_travel_distance_m: float = 22.0
    has_refuge_areas: bool = False
    fire_turning_radius_m: float = 12.0
    fire_perimeter_access_pct: float = 50.0
    min_habitable_room_area_sqm: float = 11.0
    min_room_width_m: float = 3.0
    min_kitchen_area_sqm: float = 5.5
    plinth_height_m: float = 0.60
    has_barrier_free_ramp_1_12: bool = True
    barrier_free_ramp_width_m: float = 1.5
    has_accessible_toilet_and_lift: bool = True
    has_disabled_parking_bay: bool = True

    # Sustainability, AMRUT 2.0 & Utilities
    has_cool_roof_spec: bool = True
    cool_roof_sri: int = 94
    solar_reflectance: float = 0.74
    thermal_emittance: float = 0.82
    has_dual_piping_plan: bool = False
    has_broadband_cti_duct: bool = True
    rwh_pit_volume_provided_cum: float = 16.0
    rooftop_area_sqm: Optional[float] = None
    has_on_site_wastewater_or_sewer: bool = True
    has_stp_and_swm_plan: bool = False
    has_solar_water_heating_and_bg: bool = False
    rooftop_solar_kwp_provided: float = 25.0
    connected_electrical_load_kw: float = 65.0
    has_ecbc_certificate: bool = False
    estimated_construction_cost_inr: float = 25000000.0

    # LTP & Uploaded Docs / NOCs Flags
    ltp_license_digitized_on_buildnow: bool = True
    has_shared_continuous_basement_across_owners: bool = False
    uploaded_documents: List[str] = Field(
        default_factory=lambda: [
            "REGISTERED_SALE_DEED",
            "LINK_DOCUMENTS",
            "ENCUMBRANCE_CERTIFICATE",
            "SITE_PHOTOGRAPH",
            "PROPERTY_TAX_RECEIPT",
            "APPROVED_LAYOUT_COPY",
            "ARCHITECTURAL_PLAN_PDF",
            "SINGLE_WINDOW_UNDERTAKINGS",
            "SOIL_TEST_REPORT",
            "STRUCTURAL_DESIGN_CERT",
            "CAR_INSURANCE_POLICY",
            "BUILDER_LICENSE",
        ]
    )


class ComplianceEvaluationRequest(BaseModel):
    plot: PlotAndSiteInput
    building: BuildingProposalInput
    cross_doc: Optional[CrossDocValues] = None
    extracted_provenance: List[ProvenanceField] = Field(default_factory=list)
    generate_ai_narrative: bool = True


class AmendmentStep(BaseModel):
    year_or_date: str
    document_title: str
    rule_summary: str
    status: Literal["SUPERSEDED", "ACTIVE_WINNER"]
    official_url: Optional[str] = None


class RuleFinding(BaseModel):
    rule_id: str
    category: str
    title: str
    status: Literal["PASS", "VIOLATION", "HARD_REJECT", "MISSING_DOCUMENT", "OFFICER_REVIEW", "CONFLICT_RESOLVED"]
    severity: Literal["CRITICAL", "HIGH", "MEDIUM", "INFO"] = "INFO"
    required_value: str
    proposed_value: str
    explanation: str
    remediation: Optional[str] = None
    citation: str
    page_ref: Optional[str] = None
    official_url: Optional[str] = None
    conflict_id: Optional[str] = None
    recently_amended_by_gazette: bool = False
    gazette_go_number: Optional[str] = None
    amendment_timeline: List[AmendmentStep] = Field(default_factory=list)


class CrossDocAuditItem(BaseModel):
    check_id: str
    parameter: str
    sale_deed_value: str
    survey_plan_value: str
    arch_plan_value: str
    status: Literal["MATCHED", "DISCREPANCY", "OFFICER_REVIEW"]
    adopted_statutory_value: str
    finding_note: str
    citation: str


class DocumentChecklistItem(BaseModel):
    doc_code: str
    document_name: str
    group: str
    mandatory: bool
    trigger_reason: str
    uploaded: bool
    sla_days: Optional[str] = None
    citation: str


class FeeLineItem(BaseModel):
    fee_code: str
    label: str
    amount_inr: float
    formula_used: str
    citation: str
    official_url: Optional[str] = None


class FeeAndMortgageSummary(BaseModel):
    items: List[FeeLineItem]
    total_estimated_statutory_charges_inr: float
    initial_scrutiny_fee_payable_now_inr: float
    mandatory_tdr_total_sqm: float = 0.0
    mandatory_tdr_at_permit_sqm: float = 0.0
    mandatory_tdr_before_oc_sqm: float = 0.0
    mortgage_required: bool
    mortgage_bua_sqm: float
    mortgage_rule_note: str
    permit_validity_years: int
    commencement_deadline_months: int = 6
    oc_category: str


class OfficerEscalationItem(BaseModel):
    escalation_code: str
    title: str
    statutory_reason: str
    routing_authority: str
    citation: str
    evidence_summary: str
    officer_decision: Literal["PENDING", "APPROVED_WITH_CONDITIONS", "FIELD_INSPECTION_ORDERED", "REJECTED"] = "PENDING"
    officer_remarks: Optional[str] = None
    decided_by: Optional[str] = None
    decided_at: Optional[str] = None


class JurisdictionSummary(BaseModel):
    portal: str = "BuildNow (https://buildnow.telangana.gov.in)"
    municipal_corporation_or_area: str
    cure_zone: str
    planning_authority: str
    sanctioning_authority: str
    master_plan_governing: str
    approval_pathway: Literal["INSTANT_REGISTRATION", "INSTANT_APPROVAL", "SINGLE_WINDOW"]
    pathway_label: str
    statutory_sla_days: str
    is_high_rise: bool
    statutory_road_width_m: float
    effective_gross_plot_sqm: float
    net_plot_area_sqm: float
    effective_height_for_setback_table_m: float
    setback_table_applied: str


class VisualMapGeometry(BaseModel):
    latitude: float = 17.44012
    longitude: float = 78.34892
    locality_name: str = "Gachibowli"
    plot_corners_latlng: List[List[float]] = Field(default_factory=list)
    road_widening_corners_latlng: List[List[float]] = Field(default_factory=list)
    req_envelope_corners_latlng: List[List[float]] = Field(default_factory=list)
    building_corners_latlng: List[List[float]] = Field(default_factory=list)
    above_ground_floors: int = 5
    has_stilt: bool = True
    has_podium: bool = False
    podium_floors: int = 0
    plot_width_m: float
    plot_depth_m: float
    road_width_m: float
    road_widening_depth_m: float
    corner_splay_m: float
    water_body_type: str
    required_water_buffer_m: float
    provided_water_buffer_m: float
    req_front_setback_m: float
    req_rear_setback_m: float
    req_side1_setback_m: float
    req_side2_setback_m: float
    prop_front_setback_m: float
    prop_rear_setback_m: float
    prop_side1_setback_m: float
    prop_side2_setback_m: float
    proposed_height_m: float
    permissible_height_cap_m: Optional[float] = None
    front_ok: bool
    rear_ok: bool
    side1_ok: bool
    side2_ok: bool
    buffer_ok: bool


class ComplianceReport(BaseModel):
    report_id: str
    generated_at: str
    project_title: str
    applicant_name: str
    overall_verdict: Literal["READY_FOR_SUBMISSION", "REJECTED_PRE_SCRUTINY", "NEEDS_OFFICER_REVIEW", "CONDITIONAL_SHORTFALL"]
    verdict_headline: str
    readiness_score_pct: int
    counts: Dict[str, int]
    jurisdiction: JurisdictionSummary
    visual_geometry: VisualMapGeometry
    findings: List[RuleFinding]
    conflicts_resolved: List[RuleFinding]
    cross_doc_audit: List[CrossDocAuditItem]
    document_checklist: List[DocumentChecklistItem]
    fees_and_mortgage: FeeAndMortgageSummary
    officer_escalations: List[OfficerEscalationItem]
    extracted_provenance: List[ProvenanceField] = Field(default_factory=list)
    ai_executive_summary: str = ""
    gazette_sync_active: bool = False
    active_gazette_gos: List[str] = Field(default_factory=list)
    input_snapshot: Optional[ComplianceEvaluationRequest] = None


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    question: str
    report_id: Optional[str] = None
    history: List[ChatMessage] = Field(default_factory=list)


class ChatSourceCitation(BaseModel):
    kb_file: str
    section_heading: str
    relevance_score: float
    official_url: Optional[str] = None


class ChatResponse(BaseModel):
    answer_markdown: str
    citations: List[ChatSourceCitation]
    used_gemini: bool


class OfficerDecisionRequest(BaseModel):
    escalation_code: str
    decision: Literal["APPROVED_WITH_CONDITIONS", "FIELD_INSPECTION_ORDERED", "REJECTED"]
    officer_name: str = "Sri R. Venkateshwarlu, ACP (Town Planning)"
    remarks: str
