import textwrap
import fitz  # PyMuPDF

from .schemas import ComplianceReport


def build_compliance_dossier_pdf(report: ComplianceReport) -> bytes:
    """Generates an official-style Pre-Submission Building Compliance Dossier PDF using PyMuPDF."""
    doc = fitz.open()
    page_w, page_h = 595, 842  # A4
    margin = 38

    def new_page():
        pg = doc.new_page(width=page_w, height=page_h)
        # Warm parchment top band
        pg.draw_rect(fitz.Rect(0, 0, page_w, 54), color=None, fill=(0.122, 0.227, 0.176))
        pg.insert_text((margin, 24), "NIRMANSETU  |  HYDERABAD PRE-SUBMISSION BUILDING COMPLIANCE DOSSIER", fontsize=11, fontname="helv", color=(1, 1, 1))
        pg.insert_text((margin, 40), f"Report ID: {report.report_id}   |   Generated: {report.generated_at}   |   BuildNow Telangana Portal Regime (Oct 2026)", fontsize=8, fontname="helv", color=(0.82, 0.90, 0.85))
        return pg

    def ensure_space(pg, y, need=70):
        if y + need > page_h - 46:
            pg = new_page()
            return pg, 74
        return pg, y

    pg = new_page()
    y = 74

    # Overall Verdict Banner
    v_color = (0.12, 0.34, 0.19) if report.overall_verdict == "READY_FOR_SUBMISSION" else (
        (0.14, 0.28, 0.46) if report.overall_verdict == "NEEDS_OFFICER_REVIEW" else (
            (0.58, 0.36, 0.0) if report.overall_verdict == "CONDITIONAL_SHORTFALL" else (0.65, 0.15, 0.12)
        )
    )
    v_bg = (0.90, 0.95, 0.91) if report.overall_verdict == "READY_FOR_SUBMISSION" else (
        (0.91, 0.93, 0.96) if report.overall_verdict == "NEEDS_OFFICER_REVIEW" else (
            (0.98, 0.94, 0.85) if report.overall_verdict == "CONDITIONAL_SHORTFALL" else (0.98, 0.91, 0.90)
        )
    )
    pg.draw_rect(fitz.Rect(margin, y, page_w - margin, y + 66), color=v_color, fill=v_bg, width=1.2)
    pg.insert_text((margin + 12, y + 19), f"PROJECT: {report.project_title[:75]}", fontsize=11, fontname="hebo", color=(0.1, 0.1, 0.1))
    pg.insert_text((margin + 12, y + 36), f"VERDICT: {report.overall_verdict.replace('_', ' ')}   |   READINESS SCORE: {report.readiness_score_pct}%", fontsize=10, fontname="hebo", color=v_color)
    pg.insert_text((margin + 12, y + 52), report.verdict_headline[:98], fontsize=8.5, fontname="helv", color=(0.2, 0.2, 0.2))
    y += 82

    # Jurisdiction & Pathway Box
    pg.insert_text((margin, y), "1. JURISDICTION, SANCTIONING AUTHORITY & STATUTORY PATHWAY", fontsize=10, fontname="hebo", color=(0.122, 0.227, 0.176))
    y += 6
    pg.draw_line((margin, y), (page_w - margin, y), color=(0.8, 0.78, 0.72), width=0.8)
    y += 14
    meta_rows = [
        ("Applicant / Owner", report.applicant_name),
        ("Municipal Corp / Area", f"{report.jurisdiction.municipal_corporation_or_area} ({report.jurisdiction.cure_zone})"),
        ("Sanctioning Authority", report.jurisdiction.sanctioning_authority),
        ("Governing Master Plan", report.jurisdiction.master_plan_governing),
        ("Approval Pathway", report.jurisdiction.pathway_label),
        ("Statutory Road Width", f"{report.jurisdiction.statutory_road_width_m:.1f} m (Rule 5(f)(xvii) MKS Conversion)"),
        ("Plot Area (Gross / Net)", f"{report.jurisdiction.effective_gross_plot_sqm:.2f} sq.m / {report.jurisdiction.net_plot_area_sqm:.2f} sq.m"),
        ("Setback Table Applied", report.jurisdiction.setback_table_applied),
    ]
    for lbl, val in meta_rows:
        pg.insert_text((margin + 4, y), f"{lbl}:", fontsize=8.2, fontname="hebo", color=(0.25, 0.25, 0.25))
        pg.insert_text((margin + 135, y), str(val)[:78], fontsize=8.2, fontname="helv", color=(0.1, 0.1, 0.1))
        y += 13
    y += 8

    # AI Executive Summary
    if report.ai_executive_summary:
        pg, y = ensure_space(pg, y, 65)
        pg.insert_text((margin, y), "2. PLAIN-ENGLISH EXECUTIVE SUMMARY", fontsize=10, fontname="hebo", color=(0.122, 0.227, 0.176))
        y += 12
        for ln in textwrap.wrap(report.ai_executive_summary.replace("**", ""), width=102)[:6]:
            pg, y = ensure_space(pg, y, 16)
            pg.insert_text((margin + 4, y), ln, fontsize=8.2, fontname="helv", color=(0.18, 0.18, 0.18))
            y += 11
        y += 10

    # Deterministic Rule Findings
    pg, y = ensure_space(pg, y, 60)
    pg.insert_text((margin, y), f"3. DETERMINISTIC RULE-BY-RULE COMPLIANCE AUDIT ({len(report.findings)} CHECKS)", fontsize=10, fontname="hebo", color=(0.122, 0.227, 0.176))
    y += 6
    pg.draw_line((margin, y), (page_w - margin, y), color=(0.8, 0.78, 0.72), width=0.8)
    y += 12

    for f in report.findings:
        pg, y = ensure_space(pg, y, 52)
        sc = (0.12, 0.34, 0.19) if f.status == "PASS" else (
            (0.58, 0.36, 0.0) if f.status in ("CONFLICT_RESOLVED", "MISSING_DOCUMENT") else (
                (0.14, 0.28, 0.46) if f.status == "OFFICER_REVIEW" else (0.65, 0.15, 0.12)
            )
        )
        pg.insert_text((margin + 2, y), f"[{f.status}] {f.rule_id} — {f.title[:68]}", fontsize=8.4, fontname="hebo", color=sc)
        y += 11
        pg.insert_text((margin + 10, y), f"Required: {f.required_value[:90]}", fontsize=7.6, fontname="helv", color=(0.25, 0.25, 0.25))
        y += 10
        pg.insert_text((margin + 10, y), f"Proposed: {f.proposed_value[:90]}", fontsize=7.6, fontname="helv", color=(0.15, 0.15, 0.15))
        y += 10
        pg.insert_text((margin + 10, y), f"Citation: {f.citation[:92]}", fontsize=7.2, fontname="helv", color=(0.35, 0.35, 0.35))
        y += 13

    # Fees & Mortgage
    pg, y = ensure_space(pg, y, 90)
    y += 6
    pg.insert_text((margin, y), "4. STATUTORY FEES, MANDATORY TDR & 10% BUA MORTGAGE", fontsize=10, fontname="hebo", color=(0.122, 0.227, 0.176))
    y += 6
    pg.draw_line((margin, y), (page_w - margin, y), color=(0.8, 0.78, 0.72), width=0.8)
    y += 13
    for fi in report.fees_and_mortgage.items:
        pg, y = ensure_space(pg, y, 22)
        pg.insert_text((margin + 4, y), fi.label[:72], fontsize=8.0, fontname="hebo", color=(0.15, 0.15, 0.15))
        pg.insert_text((page_w - margin - 105, y), f"INR {fi.amount_inr:,.2f}", fontsize=8.2, fontname="hebo", color=(0.122, 0.227, 0.176))
        y += 10
        pg.insert_text((margin + 10, y), fi.formula_used[:98], fontsize=7.2, fontname="helv", color=(0.35, 0.35, 0.35))
        y += 12
    pg.insert_text((margin + 4, y + 4), f"TOTAL ESTIMATED STATUTORY CHARGES: INR {report.fees_and_mortgage.total_estimated_statutory_charges_inr:,.2f}", fontsize=9.0, fontname="hebo", color=(0.122, 0.227, 0.176))
    y += 18
    if report.fees_and_mortgage.mandatory_tdr_total_sqm > 0:
        pg.insert_text((margin + 4, y), f"Mandatory TDR (G.O.95/2026): {report.fees_and_mortgage.mandatory_tdr_total_sqm:.2f} sq.m total ({report.fees_and_mortgage.mandatory_tdr_at_permit_sqm:.2f} sq.m at Permit, {report.fees_and_mortgage.mandatory_tdr_before_oc_sqm:.2f} sq.m before OC)", fontsize=7.8, fontname="hebo", color=(0.55, 0.32, 0.0))
        y += 13
    pg.insert_text((margin + 4, y), report.fees_and_mortgage.mortgage_rule_note[:102], fontsize=7.8, fontname="helv", color=(0.2, 0.2, 0.2))
    y += 12
    pg.insert_text((margin + 4, y), f"Permit Validity: {report.fees_and_mortgage.permit_validity_years} Years (Commence within 6 months)  |  OC: {report.fees_and_mortgage.oc_category[:64]}", fontsize=7.6, fontname="helv", color=(0.25, 0.25, 0.25))

    # Footer on every page
    for i, p in enumerate(doc):
        p.draw_line((margin, page_h - 32), (page_w - margin, page_h - 32), color=(0.82, 0.80, 0.74), width=0.6)
        p.insert_text(
            (margin, page_h - 20),
            f"NirmanSetu Pre-Submission Compliance Dossier  •  Deterministic Rules Engine (Phase 1)  •  Page {i+1} of {len(doc)}",
            fontsize=7.2,
            fontname="helv",
            color=(0.45, 0.45, 0.45),
        )

    out = doc.tobytes()
    doc.close()
    return out
