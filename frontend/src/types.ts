export interface ProvenanceField {
  field_name: string;
  value: any;
  unit?: string | null;
  source_document: string;
  page_number: number;
  confidence: number;
  snippet: string;
}

export interface AmendmentStep {
  year_or_date: string;
  document_title: string;
  rule_summary: string;
  status: 'SUPERSEDED' | 'ACTIVE_WINNER';
  official_url?: string | null;
}

export interface RuleFinding {
  rule_id: string;
  category: string;
  title: string;
  status: 'PASS' | 'VIOLATION' | 'HARD_REJECT' | 'MISSING_DOCUMENT' | 'OFFICER_REVIEW' | 'CONFLICT_RESOLVED';
  severity: 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'INFO';
  required_value: string;
  proposed_value: string;
  explanation: string;
  remediation?: string | null;
  citation: string;
  page_ref?: string | null;
  official_url?: string | null;
  conflict_id?: string | null;
  recently_amended_by_gazette?: boolean;
  gazette_go_number?: string | null;
  amendment_timeline: AmendmentStep[];
}

export interface CrossDocAuditItem {
  check_id: string;
  parameter: string;
  sale_deed_value: string;
  survey_plan_value: string;
  arch_plan_value: string;
  status: 'MATCHED' | 'DISCREPANCY' | 'OFFICER_REVIEW';
  adopted_statutory_value: string;
  finding_note: string;
  citation: string;
}

export interface DocumentChecklistItem {
  doc_code: string;
  document_name: string;
  group: string;
  mandatory: boolean;
  trigger_reason: string;
  uploaded: boolean;
  sla_days?: string | null;
  citation: string;
}

export interface FeeLineItem {
  fee_code: string;
  label: string;
  amount_inr: number;
  formula_used: string;
  citation: string;
  official_url?: string | null;
}

export interface FeeAndMortgageSummary {
  items: FeeLineItem[];
  total_estimated_statutory_charges_inr: number;
  initial_scrutiny_fee_payable_now_inr: number;
  mandatory_tdr_total_sqm: number;
  mandatory_tdr_at_permit_sqm: number;
  mandatory_tdr_before_oc_sqm: number;
  mortgage_required: boolean;
  mortgage_bua_sqm: number;
  mortgage_rule_note: string;
  permit_validity_years: number;
  commencement_deadline_months: number;
  oc_category: string;
}

export interface OfficerEscalationItem {
  escalation_code: string;
  title: string;
  statutory_reason: string;
  routing_authority: string;
  citation: string;
  evidence_summary: string;
  officer_decision: 'PENDING' | 'APPROVED_WITH_CONDITIONS' | 'FIELD_INSPECTION_ORDERED' | 'REJECTED';
  officer_remarks?: string | null;
  decided_by?: string | null;
  decided_at?: string | null;
}

export interface JurisdictionSummary {
  portal: string;
  municipal_corporation_or_area: string;
  cure_zone: string;
  planning_authority: string;
  sanctioning_authority: string;
  master_plan_governing: string;
  approval_pathway: 'INSTANT_REGISTRATION' | 'INSTANT_APPROVAL' | 'SINGLE_WINDOW';
  pathway_label: string;
  statutory_sla_days: string;
  is_high_rise: boolean;
  statutory_road_width_m: number;
  effective_gross_plot_sqm: number;
  net_plot_area_sqm: number;
  effective_height_for_setback_table_m: number;
  setback_table_applied: string;
}

export interface VisualMapGeometry {
  latitude?: number;
  longitude?: number;
  locality_name?: string;
  plot_corners_latlng?: number[][];
  road_widening_corners_latlng?: number[][];
  req_envelope_corners_latlng?: number[][];
  building_corners_latlng?: number[][];
  above_ground_floors?: number;
  has_stilt?: boolean;
  has_podium?: boolean;
  podium_floors?: number;
  plot_width_m: number;
  plot_depth_m: number;
  road_width_m: number;
  road_widening_depth_m: number;
  corner_splay_m: number;
  water_body_type: string;
  required_water_buffer_m: number;
  provided_water_buffer_m: number;
  req_front_setback_m: number;
  req_rear_setback_m: number;
  req_side1_setback_m: number;
  req_side2_setback_m: number;
  prop_front_setback_m: number;
  prop_rear_setback_m: number;
  prop_side1_setback_m: number;
  prop_side2_setback_m: number;
  proposed_height_m: number;
  permissible_height_cap_m?: number | null;
  front_ok: boolean;
  rear_ok: boolean;
  side1_ok: boolean;
  side2_ok: boolean;
  buffer_ok: boolean;
}

export interface ComplianceReport {
  report_id: string;
  generated_at: string;
  project_title: string;
  applicant_name: string;
  overall_verdict: 'READY_FOR_SUBMISSION' | 'REJECTED_PRE_SCRUTINY' | 'NEEDS_OFFICER_REVIEW' | 'CONDITIONAL_SHORTFALL';
  verdict_headline: string;
  readiness_score_pct: number;
  counts: {
    total_checks: number;
    passed: number;
    conflicts_resolved: number;
    violations: number;
    hard_rejects: number;
    missing_documents: number;
    officer_reviews: number;
  };
  jurisdiction: JurisdictionSummary;
  visual_geometry: VisualMapGeometry;
  findings: RuleFinding[];
  conflicts_resolved: RuleFinding[];
  cross_doc_audit: CrossDocAuditItem[];
  document_checklist: DocumentChecklistItem[];
  fees_and_mortgage: FeeAndMortgageSummary;
  officer_escalations: OfficerEscalationItem[];
  extracted_provenance: ProvenanceField[];
  ai_executive_summary: string;
  gazette_sync_active?: boolean;
  active_gazette_gos?: string[];
}

export interface PresetSummary {
  preset_id: string;
  folder: string;
  short_label: string;
  tagline: string;
  expected_verdict: string;
  project_title: string;
  locality: string;
  plot_area_sqm: number;
  height_m: number;
  occupancy: string;
}

export interface ChatSourceCitation {
  kb_file: string;
  section_heading: string;
  relevance_score: number;
  official_url?: string | null;
}

export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
  citations?: ChatSourceCitation[];
  used_gemini?: boolean;
}

export interface OfficerCase {
  report_id: string;
  project_title: string;
  applicant_name: string;
  overall_verdict: string;
  sanctioning_authority: string;
  generated_at: string;
  escalations: OfficerEscalationItem[];
}
