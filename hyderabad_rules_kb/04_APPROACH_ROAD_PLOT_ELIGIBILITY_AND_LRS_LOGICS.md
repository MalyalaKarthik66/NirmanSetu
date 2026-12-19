# 04 — Approach Road Widths, Narrow-Road Widening, Corner Splays & Unapproved Layout (LRS) Logics

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rule 4 (Table-II)**, Pages 7–8 & **Rule 5(f)(xiii), (xiv), (xvii)**, Page 11 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 50, MA&UD` dated `22.04.2019`, Amendments 3 & 4, Page 1 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/4_GOMsNo_50_MA_UD_dt_22042019.pdf))
> - `G.O.Ms.No. 143, MA&UD` dated `24.09.2024`, Amendment-2 (Category `B5`), Page 2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.143_24-09-2024.pdf))
> - `G.O.Ms.No. 131, MA&UD` dated `31.08.2020`, Pages 1–7 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.131-MA-%26-UD%2C-dt.31.08.2020.pdf)) & `BuildNow Checklist / FAQs` (`https://buildnow.telangana.gov.in/checklist/`)

---

## 1. Statutory Feet-to-Meters Road Width Conversion Table (`Rule 5(f)(xvii)`, Page 11) (`LOGIC-ROAD-001`)

> **CRITICAL DETERMINISTIC RULE:** In Telangana building approvals, `40 ft` is **NOT** `12.192m`! Under `Rule 5(f)(xvii)` of `G.O.Ms.No. 168` (Page 11), when a road width is stated in Feet (FPS) in Sale Deeds, Layout Plans, or GOs (such as `G.O.95/2026` quoting `40 ft`, `60 ft`, `80 ft`), the engine **MUST** convert road widths using this exact statutory equivalence table:

| Feet (FPS) | Statutory Meters (MKS) | Exact Math (`ft × 0.3048`) — *DO NOT USE FOR THRESHOLD BUCKETING!* |
| :---: | :---: | :---: |
| `10 ft` | **`3.0 m`** | `3.048 m` |
| `20 ft` | **`6.0 m`** | `6.096 m` |
| `25 ft` | **`7.5 m`** | `7.620 m` |
| `30 ft` | **`9.0 m`** | `9.144 m` |
| `40 ft` | **`12.0 m`** | `12.192 m` |
| `50 ft` | **`15.0 m`** | `15.240 m` |
| `60 ft` | **`18.0 m`** | `18.288 m` |
| `80 ft` | **`24.0 m`** | `24.384 m` |
| `100 ft` | **`30.0 m`** | `30.480 m` |
| `150 ft` | **`45.0 m`** | `45.720 m` |
| `200 ft` | **`60.0 m`** | `60.960 m` |

* *Why this matters:* If an applicant's deed says `30 ft road` and a naive Python script converts `30 * 0.3048 = 9.144m`, that's fine for `≥9m`; **BUT** if an applicant's deed says `40 ft road` (`12.0m` statutory) vs `Table-III` column `"Up to 12m"` vs `"Above 12m & up to 18m"`, `12.192m` would wrongly push a `40 ft` road into the `"Above 12m"` front-setback penalty bracket (`4m` instead of `3m`)! Using statutory `40 ft = 12.0m` keeps it accurately in `"Up to 12m"`!

---

## 2. Minimum Existing Approach Road Width Matrix (`Rule 4 Table-II` + `G.O.143/2024` Cat `B5`) (`LOGIC-ROAD-010`)

| Category | Area & Building Type / Occupancy | Min Existing Abutting Road Width | Exception / Concession if Road < Min | Citation |
| :---: | :--- | :---: | :--- | :--- |
| **`Cat A`** | **Old / Existing Built-Up / Congested / Gramakantam / Abadi (`Annexure-I`):** All Residential (other than Group Housing) & Commercial buildings up to **10m max height** *(other uses follow B1+)* | **`9.0 m` (`30 ft`)*** | **`*Rule 4(b)`:** If road `< 9.0m`, building permitted up to **`10.0m` height** ONLY after surrendering **`4.5m` from road centre-line** free to ULB + leaving full Table-III setback after widened line (**ZERO relaxations allowed**). | `G.O.168` p. 7–8 |
| **`Cat B1`** | **New / Approved Layout Areas:** Non-High-Rise Residential including Group Housing (`Cellar/Stilt + max 5 floors` & `≤15m` if road `<12m`), Nursery/Primary School, Religious Place, Clinic, Dispensary, Diagnostic Lab | **`9.0 m` (`30 ft`)**** | **`**Rule 4(c)`:** If road `< 9.0m`, **ONLY Individual Residential Building** permitted up to **`12.0m` height** after surrendering **`4.5m` from road centre-line** free to ULB + full Table-III setback (**Group Housing / Apartments NOT allowed on `<9m` road, except 6m approved single-plot subdivision pathway under Rule 4(f)!**). | `G.O.168` p. 7–8 |
| **`Cat B2`** | High-Rise up to `24m`; Non-High-Rise Group Housing (`Cellars + 6 floors` or `15m < height < 21m`); Group Housing `>100 units`; Group Development Scheme (`≥4000 sq.m`); Middle/High School, Tutorial, Junior College; **Commercial Complex, Office, Computer/ITES Complex**; Nursing Home/Hospital `≤ 20 beds`; Community/Function/Marriage/Assembly Hall, Cinema Theatre; Service Workshop; **All Non-High-Rise buildings `>15m` up to `<21m` height** | **`12.0 m` (`40 ft`)** | None (must abut existing `12.0m` road, or all owners along road execute approved Road Development Plan within 1 year under `Rule 5(f)(xiii)` p. 11). | `G.O.168` p. 8, `Rule 5(e)` p. 10, `G.O.143/2024` p. 2 |
| **`Cat B3`** | Degree / Professional College, Polytechnic, ITI; **Multiplex Complex (`≥3000 sq.m`), Shopping Mall (`>4000 sq.m`), Hospital `> 20 beds`**; All High-Rise buildings **`> 24m` up to `30m` height** *(plus Hotels in R1/R2 Zone >2000 sq.m per `G.O.33/2013` p. 8)* | **`18.0 m` (`60 ft`)** | None (`18.0m` existing black-topped road mandatory). | `G.O.168` p. 8 |
| **`Cat B4`** | All High-Rise Buildings **`> 30m` height** | **`24.0 m` (`30–45m` ht)<br>`30.0 m` (`>45m` ht)** | Governed strictly by `Table-IV` of `Rule 7` (`G.O.50/2019` p. 2) — plus mandatory `7m` 2-lane black-topped service road if road `≥ 30m` (`Rule 7(a)(ix)` p. 13)! | `G.O.168` p. 8, 13; `G.O.50/2019` p. 2 |
| **`Cat B5`** *(Added 24-09-2024!)* | **General Industry / Godown / Petrol / Diesel / Gas Filling Station** *(removed from B2 by `G.O.Ms.No. 143/2024`!)*:<br>• **(a) Site area `≤ 1000 sq.m`**<br>• **(b) Site area `> 1000 sq.m`** | **`9.0 m` (`≤1000 sq.m`)<br>`12.0 m`*** (`>1000 sq.m`) | **`***Rule 4(h)` (`G.O.143/2024` p. 2):** For site `>1000 sq.m` on a `9.0m` road, **Industrial Building IS PERMITTED** after road widening to `12m` (`1.5m` each side)! *(Note: In MCH Core Residential Zone, Petrol Pump still requires `18m` road per `G.O.363/2010` p. 6).* | `G.O.Ms.No.143/2024` Amend-2, p. 2 |

### Additional Road Access & Junction Conditions (`LOGIC-ROAD-011` to `014`)
* **`LOGIC-ROAD-011` (Single-Plot Approved Sub-Division Pathway — `Rule 4(f)`, Page 8):**
  * If plot is part of an approved single-plot sub-division with independent pathway access:
    * `min_pathway_width_m = 3.6` for Individual Residential Building;
    * `min_pathway_width_m = 6.0` for Non-High-Rise Group Housing Building.
* **`LOGIC-ROAD-012` (BT / CC Road Surface Condition — `G.O.Ms.No. 50/2019` Amendments 3 & 4, Page 1):**
  * `IF proposal.occupancy != "INDIVIDUAL_RESIDENTIAL" AND plot.approach_road_surface NOT IN ["BT", "CC"]:`
  * **CONDITION FLAG:** Approach road MUST be formed as Black-Topped (BT) or Cement Concrete (CC) by the applicant before issuance of **Occupancy Certificate** (`Rule 4(g)` & `Rule 26(b)(vi)`). (For Multiplexes & Group Development Schemes, `Rule 8(b)` & `G.O.486` Rule 5(ii) require existing BT road upfront).
* **`LOGIC-ROAD-013` (Mandatory Corner Plot Splay / Offset — `Rule 5(f)(xiv)`, Page 11 vs `G.O.33/2013` Page 23):**
  * Whenever `plot.is_corner_or_y_junction == True`, a triangular corner splay MUST be surrendered as part of the road junction:
    * Under `G.O.168 Rule 5(f)(xiv)` (Building Permissions):
      * `road_width_m < 12.0` -> **`3.0m × 3.0m`** splay
      * `12.0 <= road_width_m <= 24.0` -> **`4.5m × 4.5m`** splay
      * `road_width_m > 24.0` -> **`6.0m × 6.0m`** splay
    * *(Note Conflict in Layout Approvals under `G.O.33/2013` Clause 2.14.2 p. 23: `≤9m` → `3×3m`; `>9m & <18m` → `4.5×4.5m`; `≥18m` → `6×6m`! For a corner plot on a `20m` road in an HMDA layout, `G.O.33` demands `6×6m` while `G.O.168` asks `4.5×4.5m` — flag if between `4.5m` and `6.0m`!)*

---

## 3. Plot Layout Status & Unapproved Layout Regularization (LRS 2020) Logics (`LOGIC-LRS-001` to `005`)

One of the **top 3 real-world rejection reasons in Hyderabad** is applying for building permission on an **unapproved plot** without LRS regularization!

```python
# INPUTS:
#   plot.layout_status  # "APPROVED_LAYOUT" | "LRS_REGULARIZED" | "GRAMAKANTAM_ABADI" | "PRIOR_APPROVED_BUILDING_RECONSTRUCTION" | "UNAPPROVED_PLOT"
#   plot.registered_sale_deed_date  # YYYY-MM-DD (or earliest registered link deed date)
#   plot.has_agreement_of_sale_or_gpa_only  # bool

# LOGIC-LRS-001: Agreement of Sale / GPA Rejection (G.O.Ms.No.131/2020 Rule 6(a), Page 3)
IF plot.has_agreement_of_sale_or_gpa_only == True AND plot.has_registered_sale_deed == False:
    HARD_FAIL("Agreement of Sale or General Power of Attorney (GPA) is NOT accepted as ownership/LRS evidence (G.O.Ms.No.131/2020 Rule 6(a), p. 3). Registered Sale/Title Deed mandatory.")

# LOGIC-LRS-002: Approved / Regularized / Gramakantam Fast-Pass
IF plot.layout_status IN ["APPROVED_LAYOUT", "LRS_REGULARIZED", "PRIOR_APPROVED_BUILDING_RECONSTRUCTION"]:
    PASS("Valid approved/regularized plot status (verify layout copy / LRS proceeding / prior permit).")

ELIF plot.layout_status == "GRAMAKANTAM_ABADI":
    IF has_doc("GRAMAKANTAM_OWNERSHIP_CERT_OR_ASSESSMENT_CERT_WITH_TAX_RECEIPT"):
        PASS("Eligible Gramakantam/Abadi site per BuildNow Checklist B.")
    ELSE:
        FAIL_MISSING_DOC("Gramakantam/Abadi plots require Ownership Certificate from GP/ULB or Assessment Registration Certificate + Property Tax Receipt (BuildNow Checklist B).")

# LOGIC-LRS-003: Unapproved Layout Cut-Off Date & Penalty / Pro-Rata Charges
ELIF plot.layout_status == "UNAPPROVED_PLOT":
    IF plot.registered_sale_deed_date > "2020-08-26":
        HARD_FAIL(
            "Plot is in an unapproved layout with Sale Deed registered AFTER the statutory cut-off date of 26-08-2020. "
            "Per G.O.Ms.No.131/2020 Rule 2(e), Rule 6(a) & Rule 13(c) (pp. 2-3, 6) and BuildNow Checklist B, "
            "NO building permission can be granted on post-26-08-2020 unapproved plots!"
        )
    ELSE:
        # Registered on or before 26-08-2020 (Note: BuildNow FAQ Line 263 also notes self-certification cut-offs of
        # 28-10-2015 in old municipalities and 30-03-2018 in newly constituted municipalities under G.O.Ms.No.251/261/265 of 2019 where LRS was not paid):
        IF plot.has_lrs_fee_paid_or_ compounding_opt_in:
            PASS_WITH_FEES(
                "Plot registered on/before 26-08-2020: LRS Basic Regularization Charges (Rs.200-750/sq.m scaled 25%-100% by SRO value) "
                "+ 14% Pro-Rata Open Space Charges (if 10% layout open space unavailable) + min 9m road widening (6m if <100 sq.m) apply per G.O.Ms.No.131/2020 Rules 10 & 12."
            )
        ELSE:
            FLAG_WARNING_OR_ESCALATE(
                "Unapproved plot registered prior to 26-08-2020 without LRS Proceeding: LRS regularization charges + 14% pro-rata open space fee "
                "must be cleared (and for direct self-certification without LRS, check pre-28-10-2015 / pre-30-03-2018 link deed eligibility per BuildNow FAQ)."
            )
```
