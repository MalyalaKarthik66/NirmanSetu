# 11 — Statutory Fees, 10% Mortgage, Permit Validity, Occupancy Certificate (OC) & Criminal Penalty Logics

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rules 11, 19, 20, 21 (`Table-VI`), 25, 26, 27**, Pages 16–17, 24–29 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 7, MA&UD` dated `05.01.2016`, Amendment-12 (**Shelter Fee**) & Amendment-19 (**Substituted `Table-VI` Impact Fee**), Pages 4, 6 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/3_GOMsNo_7_MA_UD_dt_05012016.pdf))
> - `G.O.Ms.No. 9, MA&UD` dated `05.01.2016`, Pages 1–2 (**Revised ORRGC Special Impact Fee**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/22_GOMsNo_9_MA_UD_dt_05012016.pdf))
> - `G.O.Ms.No. 62, MA&UD` dated `21.03.2020`, Amendments III, VI, VII, Pages 2, 4–5 (**Permit Validity & OC Rules**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/6_GOMsNo_62_MA_UD_dt_21032020.pdf))
> - `G.O.Ms.No. 235, MA&UD` dated `12.12.2022`, Page 1 (**TDR Adjustment for OC Compounding & Sec 455A**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.NO.235-MA-%26-UD-dt-12.12.2022.pdf))
> - `G.O.Ms.No. 17, Ind & Comm (Mines-I)` dated `23.07.2025`, Page 1 (**Revised Environmental Impact Fee @ ₹8/sq.ft**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.17_23-07-2025.pdf))
> - `G.O.Ms.No. 45, MA&UD` dated `05.02.2026`, Page 2 (Uniform GHMC fee structure across entire CURE)
> - `Criminal-Provisions.pdf` (`TMA 2019` Sec 172, 177, 180 & `TG-bPASS Act 2020` Sec 9) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/navbar/Criminal-Provisions.pdf))

---

## 1. Deterministic Fee & Charge Calculation Formulas (`LOGIC-FEE-001` to `008`)

1. **`LOGIC-FEE-001` (Initial Scrutiny Fee & Parking Fee Exemption — `Rule 19(a)–(c)`, Page 24):**
   * `initial_application_fee_inr = min(0.02 * estimated_permit_fee_inr, 10000.0)` (Forfeited on rejection!).
   * **Parking Floor Exemption (`Rule 19(c)` p. 24 & `G.O.470/2008` p. 10):** **ZERO Building Permit Fee and ZERO City-Level/Special Impact Fee** shall be levied on parking spaces provided in Stilt, Cellar, Podium, or Upper Parking Floors!
   * **Correction User Charge (`Memo.No. 3220/PLG.III/2023` dt 16.05.2023):** `₹5,000` per application for post-submission correction in Application & Proceedings.

2. **`LOGIC-FEE-002` (Shelter Fee Replacing 20% EWS/LIG Land Reservation — `Rule 11` as substituted by `G.O.Ms.No. 7/2016` Amend-12, Page 4):**
   * *Amendment Alert:* Original 2012 `Rule 11` required setting apart `20%` physical land for EWS/LIG housing on sites `≥ 4000 sq.m` in HMDA. **`G.O.Ms.No. 7/2016` Page 4 completely replaced physical EWS land reservation in Group Housing / Group Development Schemes with a monetary Shelter Fee** triggered at **`site_area_sqm > 3000.0`**:
   * `IF proposal.type IN ["GROUP_HOUSING", "GROUP_DEVELOPMENT_SCHEME"] AND plot.total_site_area_sqm > 3000.0:`
     * `shelter_fee_inr = (0.20 * plot.total_site_area_sqm) * rate_per_sqm`
     * Where `rate_per_sqm` = **`₹750 / sq.m`** in CURE (`GHMC / Cyberabad MC / Malkajgiri MC`); **`₹600 / sq.m`** in Other Municipal Corporations; **`₹500 / sq.m`** in Selection/Special Grade Municipalities; **`₹400 / sq.m`** in Other Municipalities / NPs / GPs in HMDA Area!

3. **`LOGIC-FEE-003` (City-Level Infrastructure Impact Fee — `Rule 21 Table-VI` as substituted by `G.O.Ms.No. 7/2016` Amend-19, Page 6):**
   * **First `15.0m` Height Exemption (`Rule 21(b)` p. 25):** **ZERO City-Level Impact Fee on BUA within the first `15.0m` height** (excluding stilt floor), AND **Industrial buildings & Govt/Public non-commercial projects are 100% EXEMPT**!
   * **Substituted `Table-VI` Rates (`G.O.7/2016` Page 6 — note `G.O.7/2016` SLASHED the 2012 4-tier rates up to ₹5000/sq.m down to 2 simplified tiers max ₹1500/sq.m!):**

   | Jurisdiction | Above `15m` up to `17 Floors` (Residential) | Above `15m` up to `17 Floors` (Commercial / Office / ITES / Institutional / Educational) | **Above `17 Floors`** (Residential) | **Above `17 Floors`** (Commercial / Office / ITES / Institutional / Educational) |
   | :--- | :---: | :---: | :---: | :---: |
   | **CURE / GHMC Area** | **`₹500 / sq.m`** | **`₹1,000 / sq.m`** | **`₹750 / sq.m`** | **`₹1,500 / sq.m`** |
   | **Municipalities in HMDA Area** | `₹250 / sq.m` | `₹500 / sq.m` | `₹500 / sq.m` | `₹1,000 / sq.m` |
   | **Gram Panchayats in HMDA Area** | `₹175 / sq.m` | `₹250 / sq.m` | `₹350 / sq.m` | `₹500 / sq.m` |

   *(Note: Payment in installments permitted per `G.O.Rt.No. 278` dt 06.07.2020; Multiplexes follow Multiplex Impact Fee slabs `₹1000–₹2500/sq.m` + `₹10/sq.m` Fire Precaution Fund under `G.O.486/2007` p. 286).*

4. **`LOGIC-FEE-004` (ORR Growth Corridor Special Impact Fee — `G.O.Ms.No. 9/2016` Pages 1–2 amending `G.O.470/2008`):**
   * Applies inside the `1 km` ORRGC belt (replaces regular City-Level Impact Fee; parking & Gramakantam ≤15m exempt; payable in cash OR TDR):
     * **Up to `15m` height (`₹/sq.m`):** Residential `≤10m` = `₹30–₹75`, `10–15m` = `₹40–₹100`; Commercial/ITES `≤10m` = `₹50–₹150`, `10–15m` = `₹75–₹200` (by Zone A [Muttangi–Bongulur], Zone B [Bongulur–Shamirpet], Zone C [Shamirpet–Muttangi] & SDZ-1 vs SDZ-2).
     * **Above `15m` height:** Multiplier on `G.O.7/2016 Table-VI` = `1.25×` (Zone A SDZ-1), `1.20×` (Zone A SDZ-2), `1.15×` (Zone B SDZ-1), `1.10×` (Zone B SDZ-2), `1.05×` (Zone C SDZ-1), `1.00×` (Zone C SDZ-2). *(Plus special Kokapet Village betterment charges per `G.O.Ms.No. 205/2021` as reduced by `G.O.Ms.No. 10` dt 13.01.2022, and Link/Slip Road Special Development Charges per `G.O.Rt.No. 466` dt 12.07.2022).*

5. **`LOGIC-FEE-005` (Revised Environmental Impact Fee [EIF] — `G.O.Ms.No. 17` dt 23.07.2025 Superseding `G.O.34/2015`!):**
   * **Trigger:** `proposal.approved_total_bua_sqft > 10000.0` (`> 929.03 sq.m`).
   * **2026 Active Rate:** **`₹8.00 per sq.ft`** of total approved built-up area! *(Increased from `₹3.00/sq.ft` of `G.O.Ms.No. 34/2015` effective `23.07.2025`!)*
   * **Labour Welfare Cess (`G.O.Ms.No. 111 LET&F` dt 15.12.2009 / BOCW Cess Act 1996):** `1%` of estimated construction cost.

---

## 2. Mandatory 10% Built-Up Area Mortgage & Permit Validity Logics (`Rule 25`, `Rule 19(d)`) (`LOGIC-MORT-001` to `004`)

1. **`LOGIC-MORT-001` (10% BUA Mortgage to Sanctioning Authority — `Rule 25(d)–(e)` pp. 27–28 + `G.O.62/2020` Amend-VI p. 4):**
   * **Exemption:** `occupancy == "INDIVIDUAL_RESIDENTIAL" AND plot_area_sqm <= 200.0 AND height_m <= 7.0` -> **EXEMPT from 10% BUA mortgage & original deed cross-verification**!
   * **Mandatory Rule (All Other Buildings):** Before release of building sanction, owner MUST execute a **Notarized Mortgage Affidavit / Registered Mortgage** handing over:
     * **`10%` of Built-Up Area** (in Ground, First, or Second floor) for Apartments / Commercial / High-Rise / Individual Residential `>200 sq.m` or `>7m`;
     * **`5%` of Units** for Row Houses / Detached Houses / Cluster Housing;
     **(For Layouts: `15%` of plotted saleable area per `G.O.33/2013` p. 22 & `BuildNow FAQ` Line 235).*
   * Entered into Registration Dept **Prohibitory Property Watch Register (Section 22-A)** and released ONLY upon issuance of **Occupancy Certificate**!

2. **`LOGIC-MORT-002` (Building Permit Validity & 6-Month Commencement Rule — `Rule 19(d)` Amendment Chain!):**
   * *3-Step Amendment Evolution:*
     * `G.O.168/2012` (p. 24): `5 yrs` High-Rise/Group Dev, `3 yrs` Non-High-Rise, commence within `18 months`.
     * `G.O.7/2016` Amend-18 (p. 6): Changed all buildings to `6 yrs`, commence within `18 months`.
     * **`G.O.62/2020` Amend-III (p. 2) & `BuildNow Timelines 2026` Section F (Lines 406–422) [LATEST ACTIVE]:**
       * **High-Rise Buildings & Group Development Schemes:** Valid for **`5 Years`**;
       * **Non-High-Rise Buildings:** Valid for **`3 Years`**;
       * **Mandatory Commencement Window:** Construction MUST commence within **`6 Months`** (applicant MUST upload commencement photographs online within 6 months, plus stage-wise photos at basement, each floor slab, and completion!), revalidatable for **`+2 Years`** on payment of building permit fee!

---

## 3. Occupancy Certificate (OC), ±1m Height Tolerance & 10% Setback Compounding Logics (`Rule 26`) (`LOGIC-OC-001` to `006`)

| Check ID | OC / Deviation Parameter | Deterministic Rule (`PASS` / `COMPOUNDABLE` / `DEMOLISH`) | Citation |
| :--- | :--- | :--- | :--- |
| `LOGIC-OC-001` | **OC Exemption vs Self-Certified vs Inspected** | • `Ind. Res <= 200 sq.m & <= 7.0m ht` -> **OC Not Required** (`G.O.62/2020` Amend-VII p. 5 & `BuildNow Timelines` C1).<br>• `Non-High-Rise Ind. Res > 200 to < 500 sq.m & <= 10.0m ht` -> **Online Self-Certified Instant OC** attested by LTP (`G.O.62/2020` Rule 26(j) p. 5 & `Timelines` C2).<br>• `Plots >= 500 sq.m OR High-Rise (>=21m) OR Non-Residential` -> **Mandatory Inspected OC** (+ Final Fire Occupancy NOC for High-Rise/Fire-purview buildings + Cool Roof verification + CTI Broadband Architect Undertaking!). | `Rule 26(a),(e),(f),(m)`; `G.O.62/2020` p. 5; `G.O.49/2023` p. 2; `G.O.50/2023` |
| `LOGIC-OC-002` | **±1.0m Total Height Tolerance at OC** | `abs(as_built_height_m - sanctioned_height_m) <= 1.0 AND as_built_floors == sanctioned_floors AND fire_norms_satisfied == True` -> **PERMISSIBLE** without violation! If extra floor added OR `> +1.0m` deviation -> **`FAIL`**. | `Rule 26(b)*` Footnote, `G.O.168` p. 28 |
| `LOGIC-OC-003` | **Max 10% Side/Rear Setback Compounding (Non-High-Rise ONLY!)** | Compounding of setback deviation at OC is legally permitted **ONLY IF ALL 4 CONDITIONS HOLD**:<br>1. Building has a **valid prior Sanctioned Plan** (`unpermitted building -> ZERO compounding`);<br>2. Building is **Non-High-Rise (`< 21m`)** (`High-Rise -> ZERO setback compounding!`);<br>3. Deviation is in **Side or Rear Setbacks ONLY** (`Front Setback / Building Line violation -> ZERO compounding, summary demolition!`);<br>4. `setback_deviation_pct <= 10.0%` (`> 10% -> Revocation & Demolition!`).<br>• **Compounding Fee:** `100%` of SRO Registration land value of violated area — payable in **cash OR equivalent value of TDR** (`G.O.Ms.No. 235/2022` Amend-2 p. 1)! | `Rule 26(d)` p. 28; `G.O.235/2022` p. 1; `BuildNow FAQ` Line 359 |
| `LOGIC-OC-004` | **Penalties for Occupying Without OC** | Until OC is produced: Utility connections (Electricity/Water/Sewer) either withheld or charged at **`3×` (Triple) Tariff**, PLUS ULB levies **`2×` (Double) Property Tax** every year as penalty, and Registration/Bank Loans prohibited beyond sanctioned BUA! | `Rule 26(g)–(i)` pp. 28–29 & `G.O.50/2019` Amend-5 p. 2 |
| `LOGIC-OC-005` | **Criminal & Summary Demolition Liability (`TMA 2019 Sec 174, 177, 180` & `TG-bPASS Sec 9`)** | False self-certification, unauthorized construction, >10% deviation, or **misusing Parking area**:<br>• **Summary Demolition WITHOUT Notice** by District Collector's Special Task Force (`cost recovered from owner` + property locked in Prohibitory Register + power/water disconnected);<br>• **Imprisonment up to `3 Years`** AND/OR **Fine up to `25%` of Land + Building Value** (minimum `50%` of said fine mandatory!);<br>• **Forfeiture of 10% Mortgaged Flats / 15% Plots** + **Cancellation of Architect/LTP License & 3–5 yr Blacklisting**! | `Criminal-Provisions.pdf`; `TMA 2019` Sec 172–180; `BuildNow FAQs` Lines 357–408 |
