"""
End-to-End Automated Verification of Phase 1 (Pure PDF Upload Fidelity) + Phase 2 (Live Telangana e-Gazette Portal + 2-Layer Scraper + Regulatory Lab Before/After Flip + Reset).
"""
from pathlib import Path
import subprocess
import sys
import time
import httpx

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from backend.extractor import extract_documents_hybrid
from backend.gazette_scraper import (
    connect_and_scrape_gazette,
    disconnect_and_reset_gazette,
    publish_lab_amendments_and_sync,
)
from backend.phase2_presets import PHASE2_TEST_CASES
from backend.presets import PRESET_DEFINITIONS
from backend.rule_engine import evaluate_application
from backend.schemas import BuildingProposalInput, ComplianceEvaluationRequest, CrossDocValues, PlotAndSiteInput


def _eval_pure_pdf_folder(folder: Path):
    """Simulates a user dragging-and-dropping the 5 PDFs onto a fresh blank Upload form with ZERO preset cheating!"""
    pdfs = sorted(folder.glob("*.pdf"))
    assert len(pdfs) == 5, f"{folder.name}: expected 5 PDFs, found {len(pdfs)}"
    payload = [(p.name, p.read_bytes()) for p in pdfs]
    ext = extract_documents_hybrid(payload, use_gemini=False)
    req = ComplianceEvaluationRequest(
        plot=PlotAndSiteInput(**ext["extracted_plot"]),
        building=BuildingProposalInput(**ext["extracted_building"]),
        cross_doc=CrossDocValues(**ext["extracted_cross_doc"]),
        generate_ai_narrative=False,
    )
    return evaluate_application(req)


def main():
    # Ensure clean baseline start
    disconnect_and_reset_gazette()

    print("=" * 82)
    print("PART 1 — PURE PDF DRAG-AND-DROP EXTRACTION & EVALUATION ACROSS ALL 10 PHASE-1 CASES")
    print("=" * 82)
    for pid, meta in PRESET_DEFINITIONS.items():
        folder = ROOT / "test_inputs" / meta["folder"]
        rep = _eval_pure_pdf_folder(folder)
        assert rep.overall_verdict == meta["expected_verdict"], (
            f"Pure PDF mismatch on {pid}: got {rep.overall_verdict}, expected {meta['expected_verdict']}. "
            f"Findings: {[(f.rule_id, f.status) for f in rep.findings if f.status != 'PASS']}"
        )
        print(f"[PURE-PDF PASS] {pid} -> {rep.overall_verdict} ({rep.readiness_score_pct}%) | {rep.jurisdiction.sanctioning_authority}")

    print("\n" + "=" * 82)
    print("PART 2 — PHASE 2 LIVE TELANGANA e-GAZETTE PORTAL + 2-LAYER SCRAPER + BEFORE/AFTER FLIP")
    print("=" * 82)
    # Start Telangana e-Gazette Portal temporarily on port 8001 if not already running
    proc = None
    portal_url = "http://127.0.0.1:8001"
    try:
        r = httpx.get(f"{portal_url}/api/gov/orders", timeout=1.5)
        already_up = r.status_code == 200
    except Exception:
        already_up = False

    if not already_up:
        proc = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "backend.gov_gazette_portal:gov_app", "--host", "127.0.0.1", "--port", "8001"],
            cwd=str(ROOT),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        for _ in range(25):
            try:
                if httpx.get(f"{portal_url}/api/gov/orders", timeout=1.0).status_code == 200:
                    break
            except Exception:
                time.sleep(0.25)

    try:
        # Stage A: Reset & Connect Baseline e-Gazette -> Scrape HTML & 3 Baseline G.O. PDFs!
        httpx.post(f"{portal_url}/api/gov/reset", timeout=10.0)
        st1 = connect_and_scrape_gazette(portal_url)
        assert st1["connected"] is True
        assert len(st1["scraped_orders"]) == 3
        print(f"Stage A: Scraped {len(st1['scraped_orders'])} baseline Gazette G.O. PDFs from {portal_url}/gazette.")

        # Verify ALL 4 Phase-2 Multi-PDF folders PASS 100% BEFORE simulation amendment!
        for cid, meta in PHASE2_TEST_CASES.items():
            folder = ROOT / "phase2_test_inputs" / meta["folder"]
            rep_before = _eval_pure_pdf_folder(folder)
            assert rep_before.overall_verdict == "READY_FOR_SUBMISSION", (
                f"{cid} should PASS before amendment, got {rep_before.overall_verdict}: "
                f"{[(f.rule_id, f.status, f.proposed_value, f.required_value) for f in rep_before.findings if f.status not in ('PASS', 'CONFLICT_RESOLVED')]}"
            )
            print(f"  [BEFORE AMENDMENT -> PASS] {cid} ({meta['short_label']}): {rep_before.overall_verdict} ({rep_before.readiness_score_pct}%)")

        # Stage B: Test each Phase-2 Scenario Amendment published to e-Gazette & scraped via 2-Layer AI!
        for idx, (cid, meta) in enumerate(PHASE2_TEST_CASES.items(), start=1):
            updates = {tp["key"]: tp["to"] for tp in meta["target_parameters"]}
            go_name = f"G.O.Ms.No. {107 + idx}, MA&UD"
            st_pub = publish_lab_amendments_and_sync(updates, custom_go_number=go_name, portal_base_url=portal_url)
            assert any(o["go_number"] == go_name for o in st_pub["scraped_orders"]), f"{go_name} not found in scraped orders"

            folder = ROOT / "phase2_test_inputs" / meta["folder"]
            rep_after = _eval_pure_pdf_folder(folder)
            assert rep_after.overall_verdict == "REJECTED_PRE_SCRUTINY", (
                f"{cid} should FAIL after {go_name}, got {rep_after.overall_verdict}"
            )
            amended_findings = [f for f in rep_after.findings if f.recently_amended_by_gazette]
            assert len(amended_findings) >= 1, f"{cid} expected at least 1 finding tagged recently_amended_by_gazette"
            print(
                f"  [AFTER {go_name} -> REJECTED!] {cid}: {rep_after.overall_verdict} ({rep_after.readiness_score_pct}%) | "
                f"Flagged by Live Gazette: {[f'{f.rule_id} ({f.gazette_go_number})' for f in amended_findings]}"
            )

        # Stage C: Stop & Reset Lab -> Verify all 4 Phase-2 cases PASS again!
        st_rst = disconnect_and_reset_gazette(portal_url)
        assert st_rst["connected"] is False
        for cid, meta in PHASE2_TEST_CASES.items():
            folder = ROOT / "phase2_test_inputs" / meta["folder"]
            rep_reset = _eval_pure_pdf_folder(folder)
            assert rep_reset.overall_verdict == "READY_FOR_SUBMISSION", f"{cid} failed after reset!"
        print("Stage C: Stop & Reset verified — all 4 Phase-2 cases restored to READY_FOR_SUBMISSION (100% PASS)!")

    finally:
        disconnect_and_reset_gazette(portal_url)
        if proc is not None:
            proc.terminate()
            proc.wait(timeout=5)

    print("\nALL PHASE 1 (10/10 PURE-PDF) + PHASE 2 (4/4 LIVE GAZETTE BEFORE/AFTER/RESET) TESTS PASSED 100%!")


if __name__ == "__main__":
    main()
