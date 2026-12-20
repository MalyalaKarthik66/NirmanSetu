"""
Real-World Verification Benchmark for NirmanSetu using authentic, publicly available
Hyderabad / Telangana construction documents (GHMC, HMDA, TS-bPASS, TG Fire Services,
and Telangana Rajiv Swagruha Sale Deed).

Supports:
  --mode local : Direct in-process Python test of `extract_documents_hybrid` + `evaluate_application`
  --mode live  : End-to-end HTTP test against live Vercel production (`https://nirmansetu-telangana.vercel.app`)
"""
import argparse
import json
from pathlib import Path
import sys
import urllib.request
import uuid

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

EXTRACT_URL = "https://nirmansetu-telangana.vercel.app/api/extract"
EVALUATE_URL = "https://nirmansetu-telangana.vercel.app/api/evaluate"
DOCS_DIR = Path(__file__).parent

REAL_CASES = [
    {
        "case_id": "REAL-HYD-01",
        "title": "Sunyuga Infra — 1 Stilt + 5 Floors Residential (Kompally / Dulapalle, HMDA)",
        "files": ["01_HMDA_TSbPASS_BuildingPermit_Medchal.pdf"],
        "ground_truth": {
            "authority": "HMDA / Kompally Municipality (Medchal-Malkajgiri)",
            "district": "Medchal-Malkajgiri",
            "locality": "Dulapalle / Kompally",
            "plot_area_sqm": 1081.95,
            "floors": 5,
            "has_stilt": True,
            "expected_high_rise": False,
        },
    },
    {
        "case_id": "REAL-HYD-02",
        "title": "Incor Lakecity — 2C+1S+23 Upper Floors High-Rise (Patancheru, GHMC)",
        "files": ["02_GHMC_Revised_BuildingPermit_Patancheru.pdf"],
        "ground_truth": {
            "authority": "GHMC (Serilingampally Zone / Patancheru, Sangareddy)",
            "district": "Sangareddy",
            "locality": "Shanthi Nagar Colony, Patancheru",
            "plot_area_sqm": 90544.0,
            "floors": 23,
            "num_cellars": 2,
            "has_stilt": True,
            "expected_high_rise": True,
        },
    },
    {
        "case_id": "REAL-HYD-03",
        "title": "Lansum Eldorado Block-A — Provisional Fire NOC (Narsingi, Gandipet)",
        "files": ["03_GHMC_BuildingPermission_RERA.pdf"],
        "ground_truth": {
            "authority": "HMDA / Narsingi (Gandipet, Rangareddy) + TG Fire Services",
            "district": "Rangareddy",
            "locality": "Narsingi",
            "has_fire_noc_tag": True,
        },
    },
    {
        "case_id": "REAL-HYD-04",
        "title": "GHMC Circle-30 Building Permit — 14 Floors + 50.12 sq.m Nala Affected (Scanned OCR)",
        "files": ["04_Hyderabad_BuildingPermit_5171611.pdf"],
        "ground_truth": {
            "authority": "GHMC Circle 30 (Hyderabad)",
            "floors": 14,
            "nala_affected_sqm": 50.12,
            "setbacks_m": {"front": 13.0, "rear": 11.68, "side1": 11.04},
            "expected_outcome": "FAIL / OFFICER REVIEW (Nala affected + scanned OCR + missing NOCs)",
        },
    },
    {
        "case_id": "REAL-HYD-05",
        "title": "Aurobindo Realty / Mahira Ventures — 135m 41-Floor Skyscraper (Madhapur / Serilingampally, GHMC)",
        "files": ["05_Hyderabad_ApprovedLayoutPlan.pdf"],
        "ground_truth": {
            "authority": "GHMC / Cyberabad MC (Serilingampally / Madhapur)",
            "gross_site_area_sqm": 101198.26,
            "road_affected_sqm": 9143.48,
            "net_area_sqm": 50391.97,
            "height_m": 135.0,
            "floors": 42,
            "setbacks_m": {"front": 20.0, "rear": 15.0, "side1": 7.0, "side2": 10.53},
            "tot_lot_sqm": 5068.71,
            "expected_high_rise": True,
        },
    },
    {
        "case_id": "REAL-HYD-06",
        "title": "Hyderabad Legal Title Report 2025 (14-page Scanned Image PDF)",
        "files": ["06_Hyderabad_LegalTitleReport_2025.pdf"],
        "ground_truth": {
            "doc_type": "Scanned Legal Title Report (no building plan / dimensions)",
            "expected_outcome": "FAIL / NEEDS CONFIRMATION (missing architectural plan & NOCs)",
        },
    },
    {
        "case_id": "REAL-HYD-07",
        "title": "Hyderabad Commencement Certificate 2026 (4-page Scanned Image PDF)",
        "files": ["07_Hyderabad_CommencementCertificate_2026.pdf"],
        "ground_truth": {
            "doc_type": "Scanned Commencement Certificate (post-permit doc, not a plan)",
            "expected_outcome": "FAIL / NEEDS CONFIRMATION (missing architectural plan & NOCs)",
        },
    },
    {
        "case_id": "REAL-HYD-08",
        "title": "Telangana Rajiv Swagruha Draft Sale Deed (Bandlaguda / Uppal, Medchal-Malkajgiri)",
        "files": ["08_Telangana_Bandlaguda_SaleDeed.pdf"],
        "ground_truth": {
            "authority": "IGRS Telangana / Sub-Registrar Uppal (Medchal-Malkajgiri)",
            "doc_type": "Blank Draft Sale Deed (no architectural plan)",
            "expected_outcome": "FAIL (sale deed detected, but missing architectural plan & NOCs)",
        },
    },
]


def post_multipart(url: str, files: list[Path]) -> dict:
    boundary = f"----NirmanSetuRealTest{uuid.uuid4().hex}"
    body = bytearray()
    for fp in files:
        body.extend(f"--{boundary}\r\n".encode())
        body.extend(
            f'Content-Disposition: form-data; name="files"; filename="{fp.name}"\r\n'
            f"Content-Type: application/pdf\r\n\r\n".encode()
        )
        body.extend(fp.read_bytes())
        body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode())

    req = urllib.request.Request(
        url,
        data=bytes(body),
        headers={"Content-Type": f"multipart/form-data; boundary={boundary}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def post_json(url: str, payload: dict) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_case(case: dict, mode: str) -> dict:
    file_paths = [DOCS_DIR / fn for fn in case["files"]]
    if mode == "local":
        from backend.extractor import extract_documents_hybrid
        from backend.rule_engine import evaluate_application
        from backend.schemas import BuildingProposalInput, ComplianceEvaluationRequest, CrossDocValues, PlotAndSiteInput

        ext_resp = extract_documents_hybrid([(fp.name, fp.read_bytes()) for fp in file_paths], use_gemini=True)
        plot_dict = dict(ext_resp.get("extracted_plot") or {})
        plot_dict.setdefault("project_title", case["title"])
        bldg_dict = dict(ext_resp.get("extracted_building") or {})
        xdoc_dict = dict(ext_resp.get("extracted_cross_doc") or {})

        req_obj = ComplianceEvaluationRequest(
            plot=PlotAndSiteInput(**plot_dict),
            building=BuildingProposalInput(**bldg_dict),
            cross_doc=CrossDocValues(**xdoc_dict),
            generate_ai_narrative=False,
        )
        report = evaluate_application(req_obj).model_dump()
    else:
        ext_resp = post_multipart(EXTRACT_URL, file_paths)
        plot_dict = dict(ext_resp.get("extracted_plot") or {})
        plot_dict.setdefault("project_title", case["title"])
        bldg_dict = dict(ext_resp.get("extracted_building") or {})
        xdoc_dict = dict(ext_resp.get("extracted_cross_doc") or {})
        report = post_json(
            EVALUATE_URL,
            {
                "plot": plot_dict,
                "building": bldg_dict,
                "cross_doc": xdoc_dict,
                "generate_ai_narrative": True,
            },
        )

    jur = report.get("jurisdiction", {})
    return {
        "case_id": case["case_id"],
        "title": case["title"],
        "file": case["files"][0],
        "ground_truth": case["ground_truth"],
        "extraction": {
            "used_gemini_layer2": ext_resp.get("used_gemini_layer2"),
            "detected_uploaded_docs": ext_resp.get("detected_uploaded_docs", []),
            "extracted_plot": ext_resp.get("extracted_plot", {}),
            "extracted_building": {
                k: v for k, v in (ext_resp.get("extracted_building") or {}).items() if k != "uploaded_documents"
            },
        },
        "verification": {
            "report_id": report.get("report_id"),
            "overall_verdict": report.get("overall_verdict"),
            "readiness_score_pct": report.get("readiness_score_pct"),
            "verdict_headline": report.get("verdict_headline"),
            "sanctioning_authority": jur.get("sanctioning_authority"),
            "municipal_area": jur.get("municipal_corporation_or_area"),
            "approval_pathway": jur.get("approval_pathway"),
            "net_plot_area_sqm": jur.get("net_plot_area_sqm"),
            "setback_table_applied": jur.get("setback_table_applied"),
            "counts": report.get("counts", {}),
            "issues": [
                f"{f['rule_id']}: {f['title']} ({f['status']}) — Req: {f['required_value']} | Got: {f['proposed_value']}"
                for f in report.get("findings", [])
                if f.get("status") in ("VIOLATION", "HARD_REJECT", "MISSING_DOCUMENT", "OFFICER_REVIEW")
            ],
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["local", "live"], default="local")
    args = parser.parse_args()

    results = []
    for case in REAL_CASES:
        print(f"\n{'='*80}\n[{args.mode.upper()}] {case['case_id']}: {case['title']}")
        try:
            res = run_case(case, args.mode)
            results.append(res)
            print("EXTRACTED PLOT:", json.dumps(res["extraction"]["extracted_plot"], indent=2))
            print("EXTRACTED BLDG:", json.dumps(res["extraction"]["extracted_building"], indent=2))
            print("DETECTED DOCS:", res["extraction"]["detected_uploaded_docs"])
            print("VERIFICATION:", json.dumps({k: v for k, v in res["verification"].items() if k != "issues"}, indent=2))
            print(f"ISSUES ({len(res['verification']['issues'])}):")
            for iss in res["verification"]["issues"][:6]:
                print("  -", iss)
        except Exception as exc:
            print(f"ERROR on {case['case_id']}: {exc}")
            results.append({"case_id": case["case_id"], "error": str(exc)})

    out_path = DOCS_DIR / "REAL_HYD_VERIFICATION_RESULTS.json"
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(f"\nSaved full results to {out_path}")


if __name__ == "__main__":
    main()
