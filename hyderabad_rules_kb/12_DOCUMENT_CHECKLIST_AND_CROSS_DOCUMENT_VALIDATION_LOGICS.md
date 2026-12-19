# 12 — Project-Specific Document Checklists & Cross-Document Discrepancy Validation Logics

> **Primary Legal Sources:**
> - `BuildNow Official Applicant Checklist` (`https://buildnow.telangana.gov.in/checklist/`)
> - `BuildNow Official FAQs` (`https://buildnow.telangana.gov.in/faqs/`)
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rule 5(f)(xviii)** (pp. 11–12), **Rule 7(a)(iv)–(vi)** (p. 13), **Rule 8(e)** (p. 15), **Rule 17(e)** (pp. 23–24), **Rule 25** (p. 27), **Rule 29** (p. 30)
> - `G.O.Ms.No. 144, MA&UD` dated `24.09.2024`, Amendment-3 (`Rule 5(f)(xviii)(g)`, Page 2 — OU/JNTU Structural Proof-Check)
> - `Circular Memo No. 7860/2026/Plg` dated `01.10.2026` (Digitized BuildNow LTP License)

---

## 1. Dynamic Document Checklist Generator (`LOGIC-DOC-001` to `025`)

BuildNow does **not** use a static document list; required documents are dynamically computed from `(Pathway, Plot_Area, Height, Occupancy, Layout_Status, Site_Constraints)`:

### Group A: Universal Baseline Documents (Required for ALL Applications)
1. `DOC-01`: **Registered Sale Deed / Title Deed** (`Agreement of Sale / unregistered GPA -> REJECT` per `G.O.131/2020` p. 3).
2. `DOC-02`: **Link Documents** establishing ownership chain (mandatory check for pre-`26.08.2020` registration if unapproved layout).
3. `DOC-03`: **Encumbrance Certificate (EC)** (`Mandatory = Yes` per `BuildNow FAQ` Line 335).
4. `DOC-04`: **Front-Side Geo-Tagged Site Photograph** (+ additional site photos if work has commenced or multi-road frontage).

### Group B: Conditional Land & Revenue Documents
5. `DOC-05` (`IF property_tax_applicable`): Latest **Property Tax Receipt** (`or VLT Vacant Land Tax Receipt for last 3 years` per `BuildNow Checklist B`).
6. `DOC-06` (`IF sro_market_value_auto_fetch_unavailable`): **SRO Market Value Certificate** (required for fee, mortgage, compounding & TDR relative-value calculation).
7. `DOC-07` (`IF layout_status == "APPROVED_LAYOUT"`): **Approved Layout Plan Copy & Proceeding** (HMDA / HUDA / DTCP / GHMC).
8. `DOC-08` (`IF layout_status == "UNAPPROVED_PLOT"`): **LRS Regularization Proceeding** OR Registered Sale/Link Deed dated **on or before `26-08-2020`** (`BuildNow Checklist B` Line 232).
9. `DOC-09` (`IF layout_status == "GRAMAKANTAM_ABADI"`): **Gramakantam Ownership Certificate from GP/ULB** OR Assessment Registration Certificate + Property Tax Receipt (`BuildNow Checklist B` Line 237).
10. `DOC-10` (`IF is_addition_alteration_or_reconstruction`): **Previously Approved Building Plan & Permit Proceeding** (or pre-`01-01-1985` Property Tax / Water / Electricity bill if pre-1985 old building; or **BRS Approval Proceeding** if regularized under BRS — `BuildNow Checklist B` Lines 235–238).
11. `DOC-11` (`IF land_is_agricultural_non_converted`): **NALA Conversion Proceeding / Receipt** under Telangana Agricultural Land (Conversion for Non-Agricultural Purposes) Act (`G.O.Ms.No. 4 Rev` dt 05.01.2016; `BuildNow Timelines` B6).
12. `DOC-12` (`IF land_is_assigned_land`): **District Collector Prior NOC** (`G.O.Ms.No. 474 Rev` dt 23.08.2013 & `G.O.131/2020` Rule 2(c)).
13. `DOC-13` (`IF land_use_ambiguous_or_clu_applied`): **HMDA / DTCP Master Plan Land Use Certificate** (`3-day SLA`) / **CLU Government Order**.

### Group C: Architectural, CAD & Technical Engineering Documents
14. `DOC-14` (`IF pathway == "SINGLE_WINDOW" OR digitally_signed_plan_requested`): **Pre-DCR / BuildNow Plugin v6.3.0 AutoCAD `.dwg` + Architectural Plan PDF** (Site Plan, Key Location Plan, All Floor Plans, Stilt/Cellar/Podium Parking & Ramp Plans, Terrace Plan, Sections, Elevations, Area & FAR/Setback Schedule, RWH/STP/Dual-Piping/EV/CTI Demarcation).
15. `DOC-15` (`IF pathway == "SINGLE_WINDOW"`): **Single-Window Notarized Undertakings & Declarations** (`Rule 25(a)–(b)` Demolition Affidavit, `Rule 25(d)` 10% BUA Mortgage Affidavit if `>200 sq.m` or `>7m`).
16. `DOC-16` (`IF height_m > 10.0` — `Rule 5(f)(xviii)` pp. 11–12):
    * **(a) Soil Test / Geotechnical Investigation Report** by empanelled consultant;
    * **(b) Structural Designs & Drawings** considering Soil Bearing Capacity, signed by licensed Structural Engineer;
    * **(c) Multi-Party Signatures + Digitized BuildNow LTP License IDs** (Owner, Licensed Builder/Developer, CoA-Registered Architect, Structural Engineer);
    * **(d) Attested Registered Joint Development Agreement (JDA)** (if builder/developer involved);
    * **(e) ₹100 Stamp Paper Undertaking** not to hand over possession prior to Occupancy Certificate;
    * **(f) Contractor's All Risks (CAR) Insurance Policy** covering construction period!
17. `DOC-17` (`IF occupancy == "HEAVY_INDUSTRY" OR is_major_high_rise_requiring_proof_check`): **Third-Party Structural Design Proof-Check Certificate from JNTU / Osmania University** (`G.O.Ms.No. 144/2024` Rule 5(f)(xviii)(g) p. 2; `BuildNow Timelines` B8 — 10-day SLA).
18. `DOC-18` (`IF occupancy IN ["APARTMENT", "GROUP_HOUSING", "GROUP_DEVELOPMENT", "HIGH_RISE", "COMMERCIAL_COMPLEX"]` — `Rule 29(e)` p. 30): **Valid Builder / Developer License** registered with ULB/HMDA *(Individual houses, educational, institutional, industrial & public agency buildings exempt under Rule 29(e))*.
19. `DOC-19` (`IF site_area_sqm >= 4000.0 AND is_group_development` — `Rule 8(e)` p. 15): **Services & Utilities Plan + Landscaping/Water-Recycling Plan + Internal Circulation & Common Pool Parking Plan**.
20. `DOC-20` (`IF uses_tdr == True OR mandatory_highrise_tdr_above_10_floors` — `Rule 17(e)` & `G.O.95/2026`): **Valid TDR Certificate(s) / TDR Bank Digital Token + ₹100 Stamp Paper TDR Utilization Agreement (`Annexure-XI`) + Registered Gift Deed** (if self-surrendered road/lake land).

### Group D: External Statutory NOCs (Triggered Strictly by Site & Building Thresholds)
21. `DOC-21`: **Provisional Fire NOC + Certified Fire Drawings** (`Residential >= 24m` per `Rc.No.3455/MSB/2026`; `Commercial/Hotel/Hospital/College/Industrial >= 15m`; `School/Cinema/Function Hall/Multiplex/Assembly plot >= 500 sq.m OR height >= 6m`).
22. `DOC-22`: **AAI Height Clearance NOC** (`Air Funnel / CCZM zone OR height > 18m` per `BuildNow Depts` Line 264; `IAF Hakimpet NOC` if in `G.O.336/1995` 4km funnel).
23. `DOC-23`: **Irrigation Dept + Revenue Dept FTL/Buffer NOC** (`If abutting lake/river/nala/kunta`; Irrigation NOC waived if final FTL notified in CURE TDR cases per `G.O.16/2026` p. 3).
24. `DOC-24`: **SEIAA Environmental Clearance (EC)** (`Total covered BUA >= 20,000 sq.m OR Site >= 50 Ha`).
25. `DOC-25`: **Traffic Police NOC + Traffic Impact Study** (`Multiplex / Cinema Theatre / Petrol Bunk`); **NMA NOC** (`100–200m from ASI Monument`); **Heritage Committee NOC** (`Heritage precinct`); **HMWSSB Water Feasibility & Pipeline NOC** (`Large projects / near trunk pipeline`); **Forest / Excise Tree-Felling NOC** (`If cutting WALTA / Toddy trees`).

---

## 2. Cross-Document Consistency & Fraud/Error Detection Rules (`LOGIC-XDOC-001` to `008`)

A real municipality scrutinizer **NEVER** trusts a single form field—they cross-verify values across documents. Our engine MUST run these 8 deterministic cross-checks:

1. **`LOGIC-XDOC-001` (3-Way Plot Area Reconciliation: Sale Deed vs. Survey Plan vs. Architectural Area Statement):**
   * Let `A_deed = sale_deed.plot_area_sqm`, `A_survey = survey_plan.measured_area_sqm`, `A_arch = arch_plan.declared_gross_plot_area_sqm`.
   * **Rule:** Scrutinizers adopt **`effective_gross_plot_area = min(A_deed, A_survey)`**!
   * `IF A_arch > min(A_deed, A_survey) * 1.005:` -> **`FAIL_DISCREPANCY` ("Architectural plan claims gross plot area larger than Sale Deed / Physical Survey extent! Permissible coverage, parking, and setback bracket must be computed on the LOWER of Sale Deed and Survey area.")**
   * `IF abs(A_deed - A_survey) / A_deed > 0.05:` -> **`ESCALATE_TO_OFFICER` ("More than 5% discrepancy between Registered Sale Deed extent and Survey Sketch; requires Revenue/Town Planning physical boundary verification.")**

2. **`LOGIC-XDOC-002` (Road Width Discrepancy: Applicant Form vs. Sale Deed Schedule vs. Survey/Master Plan):**
   * If applicant enters `road_width = 12.0m (40 ft)` to unlock `>15m` height or Category `B2` commercial use, **BUT** Sale Deed property schedule ("North by: 30 ft wide road") or Survey Plan shows `9.0m (30 ft)`:
   * **`FAIL_DISCREPANCY` ("Abutting road width mismatch: Form declares 12.0m, whereas Sale Deed / Survey records 9.0m (30 ft). Existing physical road width on ground governs Table-II & Table-IV eligibility (Rule 4(a)), unless Master Plan road-widening land is surrendered under Rule 5(f)(xiii) / Rule 16.")**

3. **`LOGIC-XDOC-003` (Survey Number & Village/Mandal Match Across All Certificates):**
   * `sale_deed.survey_no == ec.survey_no == land_use_cert.survey_no == arch_plan_title_block.survey_no`. Any mismatch -> **`FAIL_DISCREPANCY`**.

4. **`LOGIC-XDOC-004` (Parking Schedule Table vs. Actual Bay & Floor Geometry Sum):**
   * `IF abs(area_statement.claimed_parking_sqm - sum(basement_stilt_podium_net_parking_sqm)) > 5.0:` -> **`FAIL_DISCREPANCY` ("Declared parking area in Area Statement does not match actual net parking floor drawings (after deducting >10% utilities or >25 sq.m stilt watchman/WC).")**

5. **`LOGIC-XDOC-005` (Section Drawing Total Height vs. Floor-by-Floor Height Sum):**
   * `sum(floor_to_floor_heights_above_ground) != section_drawing.declared_total_height_m` (accounting for stilt exclusion in Non-High-Rise Table-III vs inclusion in Banjara Hills Table-I and Fire/AAI total physical height!) -> **`FAIL_DISCREPANCY`**.

6. **`LOGIC-XDOC-006` (Owner Name vs. Applicant Name Without JDA / Lease / Authorization):**
   * `IF applicant.name != sale_deed.purchaser_name AND NOT has_doc("REGISTERED_JDA_OR_GPA_OR_LEASE"):` -> **`FAIL_MISSING_DOC` ("Applicant name differs from Registered Sale Deed owner, and no Registered Development Agreement / Authorization is uploaded.")**

7. **`LOGIC-XDOC-007` (NOC Validity & Expiry Check):**
   * Verify issue date and expiry date on Provisional Fire NOC, AAI NOC (`typically 5–8 yrs`), EC, and LTP CoA/Municipal License (`expired license -> FAIL`).

8. **`LOGIC-XDOC-008` (Net Plot Area Deduction Audit):**
   * `IF master_plan_road_widening_sqm > 0 OR corner_splay_sqm > 0:` Verify `arch_plan.net_plot_area_sqm == gross_plot_area_sqm - road_widening_sqm - corner_splay_sqm`, and verify setbacks are drawn **AFTER** the widened road line (`Rule 5(f)(i)`, Page 10)!
