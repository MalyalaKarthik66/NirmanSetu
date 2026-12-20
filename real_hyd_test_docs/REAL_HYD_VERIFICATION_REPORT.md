# NirmanSetu — Real Hyderabad Construction Documents Verification Report

**Tested Live Against:** `https://nirmansetu-telangana.vercel.app` (`/api/extract` → `/api/evaluate`)  
**Date:** December 20, 2026  
**Test Script:** [`run_real_hyd_tests.py`](run_real_hyd_tests.py)  
**Raw JSON Output:** [`REAL_HYD_VERIFICATION_RESULTS.json`](REAL_HYD_VERIFICATION_RESULTS.json)

---

## 1. Real Hyderabad Documents Collected in `real_hyd_test_docs/`

| File | Real Source Document | Authority / Jurisdiction | Type |
| :--- | :--- | :--- | :--- |
| `01_HMDA_TSbPASS_BuildingPermit_Medchal.pdf` | M/S Sunyuga Infra Pvt Ltd (`004020/BP/HMDA/0517/MED/2021`) — `1 Stilt + 5 Upper Floors`, `1,081.95 sq.m` at Dulapalle, Kompally | HMDA / Kompally Municipality (Medchal-Malkajgiri) | Digital Text PDF (5 pp) |
| `02_GHMC_Revised_BuildingPermit_Patancheru.pdf` | Incor Lakecity Projects Pvt Ltd (`5951/GHMC/SLP/2023-BP`) — `2 Cellars + 1 Stilt + 23 Upper Floors`, `68.99m`, `90,544 sq.m` net at Patancheru | GHMC Serilingampally / Sangareddy | Digital Text PDF (4 pp) |
| `03_GHMC_BuildingPermission_RERA.pdf` | Lansum Eldorado Block-A (`ACK. No. 298930002019`) — Provisional Fire NOC at Narsingi, Gandipet | Telangana State Disaster Response & Fire Services | Digital Text PDF (14 pp) |
| `04_Hyderabad_BuildingPermit_5171611.pdf` | GHMC Building Permit (`1/C30/08369/2019`) — 14 upper floors + Nala affected `50.12 sq.m` | GHMC Circle 30 | Scanned OCR PDF |
| `05_Hyderabad_ApprovedLayoutPlan.pdf` | M/s Mahira Ventures / Aurobindo Realty (`1/C21/01121/2020`) — `3 Cellars + 1 Stilt + 41 Upper Floors`, `135.0m`, `50,391.97 sq.m` net at Khanamet / Madhapur | GHMC Serilingampally / Cyberabad MC | Digital Text PDF (4 pp) |
| `06_Hyderabad_LegalTitleReport_2025.pdf` | Legal Title & Encumbrance Report (2025 RERA Filing) | Sub-Registrar / Legal Counsel | Scanned Image PDF (14 pp) |
| `07_Hyderabad_CommencementCertificate_2026.pdf` | Commencement Certificate (2026 RERA Filing) | Municipal Authority | Scanned Image PDF (4 pp) |
| `08_Telangana_Bandlaguda_SaleDeed.pdf` | Telangana Rajiv Swagruha Corporation Ltd Draft Sale Deed (Bandlaguda / Uppal) | IGRS Telangana / Sub-Registrar Uppal | Digital Text PDF (7 pp) |

---

## 2. Live Verification Results vs. Ground Truth

> **Important Note on Single-PDF Uploads:** In these automated benchmarks, we uploaded **only 1 real PDF per case** with **zero manual form overrides** to stress-test NirmanSetu's 3-layer PDF extractor and deterministic Telangana Building Rules engine. Because a complete TG-bPASS / BuildNow application requires a full multi-document dossier (Sale Deed + EC + Survey Sketch + Architectural Plan + Fire NOC + AAI NOC + STP + TDR), NirmanSetu **correctly flags missing accompanying NOCs/certificates** while verifying every extracted geometric & statutory rule.

| Case ID | Real Building & Locality | Key Extracted Values vs. Ground Truth | Authority & Table Applied | Verification Accuracy Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **REAL-HYD-01** | **Sunyuga Infra** (`1S+5F`, Dulapalle / Kompally) | Plot `1,081.95 sq.m` (**Exact**), `5` habitable floors + Stilt (**Exact**), BUA `2,586.05 sq.m` (**Exact**), `Sy.No. 175/P` (**Exact**) | Cyberabad MC (`<= 10 Floors` Delegation — G.O.45/2026) • Table-III Residential | **Accurate.** Correctly identified non-high-rise (`<= 10 floors`), Table-III, and flagged missing setback/tot-lot fields not printed in the permit summary letter + 9 missing dossier docs. |
| **REAL-HYD-02** | **Incor Lakecity** (`2C+1S+23F`, `68.99m`, Patancheru) | Gross `99,585.45 sq.m`, Road Surrender `9,029.64 sq.m`, Net `90,544.0 sq.m`, Height `68.99m`, `23` floors, Setbacks `17.02m / 200.46m / 17.0m / 17.0m`, Tot-Lot `12,270.05 sq.m`, Parking `102,496.6 sq.m` (**100% Exact**) | Metropolitan Commissioner, HMDA • Table-IV High-Rise @ `66.0m` | **Accurate.** Setbacks (`>= 17m`), Tot-Lot (`>= 9,054 sq.m`), and Parking **PASSED**. Correctly flagged 2026 G.O.95 mandatory TDR, missing Fire/AAI NOCs, and 18m road vs. 30m Table-IV high-rise requirement. |
| **REAL-HYD-03** | **Lansum Eldorado Block-A** (Fire NOC, Narsingi, Gandipet) | Detected `PROVISIONAL_FIRE_NOC` tag (**Exact**), Height `128.8m`, Setbacks `15m / 18m / 15m / 15m` | Metropolitan Commissioner, HMDA (>10 Floors) • Table-IV High-Rise @ `128.8m` | **Accurate.** Because a Fire NOC PDF does not include plot area or road width, NirmanSetu used safe defaults (`500 sq.m` / `12m`) and flagged high-rise minimum plot area & road width for human confirmation (Layer-3 review). |
| **REAL-HYD-04** | **Aurobindo Realty / Mahira Ventures** (`3C+1S+41F`, `135.0m`, Khanamet / Madhapur) | Gross `101,198.26 sq.m`, Road Surrender `9,143.48 sq.m`, Net `50,391.97 sq.m`, Road `45.0m`, Height `135.0m`, `41` floors, `3` cellars, Tot-Lot `5,068.71 sq.m` (**100% Exact**) | Metropolitan Commissioner, HMDA (`> 10 Floors` CURE Delegation, Revenue Shared with Cyberabad MC) • Table-IV High-Rise @ `132.0m` | **Accurate.** Road width (`45m >= 30m`), Tot-Lot (`5,068.71 >= 5,039.2 sq.m`), Owner identity, and CURE >10-floor HMDA routing all **PASSED**. Correctly flagged missing Fire NOC, TDR, and STP/SWM in the single-PDF upload. |

---

## 3. Real-World Bugs Discovered & Fixed During Testing

Testing with authentic Hyderabad GHMC/HMDA PDFs uncovered **3 real-world issues** that synthetic demo PDFs never triggered — all 3 were immediately fixed and deployed to Vercel production:

1. **Layer-2 Gemini Schema Key Mismatch (`backend/extractor.py`):** Previously, Gemini Layer-2 did not receive the canonical `PlotAndSiteInput` / `BuildingProposalInput` field list, causing it to return ad-hoc keys (e.g., `extent_sq_mt`, `total_built_up_area_sq_mt`) that were ignored by the rule engine. Fixed by embedding the exact Pydantic schema keys and filtering output strictly against valid model fields, plus adding real GHMC/HMDA/Fire NOC document tag signatures.
2. **Tot-Lot 10% Calculation Basis (`backend/rule_engine.py` — `LOGIC-TOTLOT-001`):** Previously computed on `gross_plot_area_sqm` instead of `net_plot_area_sqm`, which falsely flagged Aurobindo Realty's GHMC-sanctioned `5,068.71 sq.m` Tot-Lot (`10.06%` of `50,391.97 sq.m` net area). Fixed to compute against `net_plot_area_sqm` per G.O.Ms.No.168 Rule 7(a)(vii).
3. **Corporate Owner vs. Authorized Signatory Matching (`backend/rule_engine.py` — `LOGIC-XDOC-006`):** Previously used strict equality, which falsely flagged `"M/s Mahira Ventures Private Limited"` vs. `"M/s Mahira Ventures Private Limited (Formerly known as ...) represented by Authorized Signatory ..."`. Fixed with normalized entity-name containment matching.
