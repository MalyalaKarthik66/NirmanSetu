"""Exhaustive automated verification across all 10 multi-PDF Hyderabad test cases."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from backend.extractor import extract_documents_hybrid
from backend.pdf_dossier import build_compliance_dossier_pdf
from backend.presets import PRESET_DEFINITIONS
from backend.rag_assistant import RAG_INDEX, answer_regulatory_question
from backend.rule_engine import evaluate_application
from backend.schemas import ChatMessage


def run_all_tests():
    passed = 0
    failed = 0
    print("=" * 78)
    print("NIRMANSETU PHASE 1 — FULL DETERMINISTIC & MULTI-PDF PIPELINE TEST SUITE")
    print("=" * 78)
    print(f"RAG KB chunks indexed: {len(RAG_INDEX.chunks)}")
    assert len(RAG_INDEX.chunks) > 50, "RAG index should contain >50 chunks from hyderabad_rules_kb/"

    for pid, meta in PRESET_DEFINITIONS.items():
        folder = ROOT / "test_inputs" / meta["folder"]
        pdfs = sorted(folder.glob("*.pdf"))
        assert len(pdfs) == 5, f"{pid}: expected 5 PDFs, got {len(pdfs)}"

        # 1. Test Layer-1 PDF Extraction (without hitting Gemini quota in batch unit test)
        payload = [(p.name, p.read_bytes()) for p in pdfs]
        ext = extract_documents_hybrid(payload, use_gemini=False)
        assert len(ext["documents"]) == 5, f"{pid}: extraction returned {len(ext['documents'])} docs"
        assert len(ext["provenance"]) >= 6, f"{pid}: too few provenance fields"

        # 2. Test Deterministic Rule Engine
        req = meta["request"]
        req.generate_ai_narrative = False
        rep = evaluate_application(req)

        ok_verdict = rep.overall_verdict == meta["expected_verdict"]
        status_tag = "PASS" if ok_verdict else "FAIL"
        if ok_verdict:
            passed += 1
        else:
            failed += 1

        print(
            f"[{status_tag}] {pid} ({meta['short_label']})\n"
            f"       Verdict: {rep.overall_verdict} (expected {meta['expected_verdict']}) | Score: {rep.readiness_score_pct}%\n"
            f"       Authority: {rep.jurisdiction.sanctioning_authority}\n"
            f"       Counts: pass={rep.counts['passed']} conflicts={rep.counts['conflicts_resolved']} "
            f"viol={rep.counts['violations']} hard={rep.counts['hard_rejects']} "
            f"missing={rep.counts['missing_documents']} esc={rep.counts['officer_reviews']}\n"
            f"       Fees: INR {rep.fees_and_mortgage.total_estimated_statutory_charges_inr:,.0f} | "
            f"TDR Permit: {rep.fees_and_mortgage.mandatory_tdr_at_permit_sqm:.1f} sq.m | "
            f"PDF Extract Tags: {len(ext['detected_uploaded_docs'])}"
        )

        # Scenario-specific statutory assertions!
        if pid == "input_01":
            assert rep.jurisdiction.approval_pathway == "INSTANT_REGISTRATION"
            assert rep.fees_and_mortgage.total_estimated_statutory_charges_inr == 1.0
            assert not rep.fees_and_mortgage.mortgage_required
        elif pid == "input_02":
            assert "Malkajgiri" in rep.jurisdiction.municipal_corporation_or_area
            assert any(c.check_id == "LOGIC-XDOC-002" and c.status == "DISCREPANCY" for c in rep.cross_doc_audit)
            assert any(f.conflict_id == "CONF-05" for f in rep.conflicts_resolved)
            assert any(f.rule_id == "LOGIC-ENV-001" and f.status == "VIOLATION" for f in rep.findings)
            assert any(f.rule_id == "LOGIC-ENV-020" and f.status == "VIOLATION" for f in rep.findings)
        elif pid == "input_03":
            assert "Cyberabad" in rep.jurisdiction.municipal_corporation_or_area
            assert any(f.conflict_id == "CONF-02" and "EXEMPT" in f.title.upper() for f in rep.conflicts_resolved)
            assert any(f.rule_id == "LOGIC-HR-001B" for f in rep.conflicts_resolved)
        elif pid == "input_04":
            assert "HMDA" in rep.jurisdiction.sanctioning_authority
            assert any(f.rule_id == "LOGIC-SITE-003" and f.status == "VIOLATION" for f in rep.findings)
            assert any(f.rule_id == "LOGIC-TDR-025" and f.status == "VIOLATION" for f in rep.findings)
            assert any(f.rule_id == "LOGIC-SITE-056" and f.status == "MISSING_DOCUMENT" for f in rep.findings)
        elif pid == "input_05":
            assert any(f.conflict_id == "CONF-06" for f in rep.conflicts_resolved)
            assert any(f.conflict_id == "CONF-07" for f in rep.conflicts_resolved)
            assert any(f.conflict_id == "CONF-03" for f in rep.conflicts_resolved)
            assert rep.fees_and_mortgage.mandatory_tdr_at_permit_sqm == 350.0
        elif pid == "input_06":
            assert any(f.rule_id == "LOGIC-SITE-024" and f.status == "VIOLATION" for f in rep.findings)
        elif pid == "input_07":
            assert any(f.rule_id == "LOGIC-SITE-040" and f.status == "HARD_REJECT" for f in rep.findings)
        elif pid == "input_08":
            assert any(f.rule_id == "LOGIC-SITE-010" and f.status == "HARD_REJECT" for f in rep.findings)
            assert any(f.rule_id == "LOGIC-SITE-011" and f.status == "HARD_REJECT" for f in rep.findings)
        elif pid == "input_09":
            assert any(f.rule_id == "LOGIC-LRS-003" and f.status == "HARD_REJECT" for f in rep.findings)
        elif pid == "input_10":
            esc_codes = {e.escalation_code for e in rep.officer_escalations}
            for needed in ("ESC-02", "ESC-03", "ESC-03B", "ESC-05", "ESC-13", "ESC-16"):
                assert needed in esc_codes, f"input_10 missing escalation {needed}; got {esc_codes}"

        # 3. Test PDF Dossier Generation
        pdf_bytes = build_compliance_dossier_pdf(rep)
        assert pdf_bytes.startswith(b"%PDF") and len(pdf_bytes) > 2500

    # 4. Test Live Gemini RAG Chatbot on input_04
    rep04 = evaluate_application(PRESET_DEFINITIONS["input_04"]["request"])
    chat_res = answer_regulatory_question(
        "Why did my Kokapet 18-floor hotel fail the lake buffer check and what mandatory TDR applies under G.O.95/2026?",
        rep04,
        [ChatMessage(role="user", content="Hi")],
    )
    print("\n" + "-" * 78)
    print(f"RAG Chatbot check -> used_gemini={chat_res.used_gemini}, citations={len(chat_res.citations)}")
    print("Top citation:", chat_res.citations[0].kb_file if chat_res.citations else "None")
    print("Answer preview:", chat_res.answer_markdown[:300].replace("\n", " "))
    print("=" * 78)
    print(f"SUMMARY: {passed}/10 PASSED, {failed} FAILED")
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()
