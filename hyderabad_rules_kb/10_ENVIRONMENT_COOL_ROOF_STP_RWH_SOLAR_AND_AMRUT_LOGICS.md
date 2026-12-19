# 10 — Sustainability, Cool Roof, AMRUT 2.0 (Dual Piping / EV / Broadband), STP, RWH, Solar & ECBC Logics

> **Primary Legal Sources:**
> - **Telangana Cool Roof Policy (2023–2028):** `G.O.Ms.No. 50, MA&UD` dated `31.03.2023` ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.MsNo.50%2C-Dt.31.03.2023-with-Annexure.pdf))
> - **AMRUT 2.0 Building Amendments:** `G.O.Ms.No. 49, MA&UD` dated `31.03.2023`, Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO-49-dt.31.3.2023-amendment-to-GO-168.pdf))
> - **STP & Solid Waste (`≥ 10,000 sq.m`):** `G.O.Ms.No. 135, MA&UD` dated `12.05.2017`, Page 1 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/13_GOMsNo_135_MA_UD_dt_12052017.pdf)) & **Universal On-Site Wastewater:** `G.O.Ms.No. 62, MA&UD` dated `21.03.2020`, Page 1
> - **Rainwater Harvesting (`≥ 300 sq.m`):** `G.O.Ms.No. 350, MA` dated `09.06.2000` (`Annexure-VI` of `G.O.168`, Pages 322–323) & `Rule 15(a)(vii)`, Page 20
> - **Solar, Water Recycling & Common Amenities Block:** `G.O.Ms.No. 168/2012` **Rule 15(a)(x)–(xii)**, Page 21 + `G.O.Ms.No. 7/2016` Amendment-15, Pages 4–5
> - **Energy Conservation Building Code (ECBC):** `G.O.Ms.No. 30, MA&UD` dated `28.01.2014` ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/12_GOMsNo_30_MA_UD_dt_28012014.pdf))
> - **C&D Waste & Tree Felling:** `GHMC Cir.No. E-337944/TPS/HO/GHMC/2023/1235` dated `20.10.2023` & `BuildNow Departments` Lines 306–310 (`WALTA Act, 2002`)

---

## 1. Telangana Cool Roof Policy (`G.O.Ms.No. 50` dt 31.03.2023) (`LOGIC-ENV-001` to `002`)

```python
# LOGIC-ENV-001: Mandatory Cool Roof Trigger
cool_roof_mandatory = (
    proposal.is_government_building == True
    OR proposal.occupancy != "RESIDENTIAL"  # ALL Commercial, Hotel, Hospital, School, Mall, Office, Industrial of ANY size!
    OR (proposal.occupancy IN ["INDIVIDUAL_RESIDENTIAL", "RESIDENTIAL_APARTMENT", "GROUP_HOUSING"]
        AND plot.area_sqm >= 500.0)  # >= 600 sq. yards (~501.67 sq.m; portal threshold 500 sq.m / 600 sq.yds)
)

# LOGIC-ENV-002: Thermal Performance Standards (Mandatory Gate for Occupancy Certificate!)
IF cool_roof_mandatory == True:
    IF NOT (proposal.has_cool_roof_spec == True
            AND proposal.cool_roof_sri >= 90
            AND proposal.solar_reflectance >= 0.70
            AND proposal.thermal_emittance >= 0.75):
        FAIL(
            "Mandatory Cool Roof compliance missing under G.O.Ms.No.50 dt 31-03-2023 (Telangana Cool Roof Policy 2023-2028): "
            "Required for ALL non-residential buildings and residential plots >= 600 sq.yds (500 sq.m). "
            "Roof specification must declare Solar Reflectance Index (SRI) >= 90, Solar Reflectance >= 0.70, and Thermal Emittance >= 0.75 (strictly verified before OC)."
        )
```

---

## 2. AMRUT 2.0 Mandates: Dual Piping, EV Charging & Broadband/CTI Telecom Ducts (`G.O.Ms.No. 49` dt 31.03.2023, Pages 1–2) (`LOGIC-ENV-010` to `012`)

1. **`LOGIC-ENV-010` (Mandatory Dual Piping System — `Rule 15(g)`, Page 1):**
   * **Trigger:** `proposal.total_bua_sqm >= 10000.0` **OR** `(proposal.is_group_housing == True AND proposal.dwelling_units >= 100)`.
   * **Requirement:** Two separate plumbing pipe networks MUST be shown in plumbing drawings — (1) Potable water strictly for drinking, cooking, and bathing ONLY; (2) Non-potable / reclaimed / treated greywater-wastewater for flushing, landscaping, and all other uses.
   * `IF trigger == True AND proposal.has_dual_piping_plan == False THEN FAIL("Dual Piping System mandatory under G.O.Ms.No.49 dt 31-03-2023 (Rule 15(g), Page 1) for constructions >= 10,000 sq.m or Group Housing >= 100 units.")`

2. **`LOGIC-ENV-011` (Broadband / Wi-Fi Rooftop Zone & Common Telecom Duct [CTI] — `Rule 15(h)` & `Rule 26(m)`, Pages 1–2):**
   * **Trigger:** **ALL new multi-unit / commercial / non-individual building constructions!**
   * **Requirement:** Plans MUST demarcate:
     1. Rooftop & internal space with 24×7 reliable power supply for broadband/digital connectivity antenna & equipment;
     2. **Computer Telephony Integration (CTI)** common vertical/horizontal duct leading to a common Telecom Room accessible on a non-discriminatory basis to all Telecom/ISP service providers.
   * **OC Gate (`Rule 26(m)`, Page 2):** Occupancy Certificate **CANNOT** be granted without an Architect/Engineer undertaking certifying CTI installation!

3. **`LOGIC-ENV-012` (CEA / Ministry of Power EV Charging — `Rule 15(f)`, Page 1 & `G.O.62/2020` Page 1):**
   * Mandatory in all parking areas (except individual residential houses) per CEA Measures of Safety Regulations 2010 & MoP Consolidated EV Charging Guidelines.

---

## 3. Rainwater Harvesting (RWH), On-Site Wastewater, STP, Solar & Amenities Block (`LOGIC-ENV-020` to `028`)

| Check ID | Sustainability / Service Rule | Trigger Condition | Exact Quantitative Formula / Requirement | Legal Source |
| :--- | :--- | :--- | :--- | :--- |
| `LOGIC-ENV-020` | **Rainwater Harvesting (RWH) Percolation Pits & Filter Tank** | `plot_area_sqm >= 300.0` *(and all layouts)* | • **Compulsory Percolation Volume:** **`total_rwh_pit_volume_cum >= 6.0 * (rooftop_area_sqm / 100.0)`** (`>= 6 m³` per `100 sq.m` of roof area!).<br>• Standard pit size: `1.2m × 1.2m × 2.0–2.5m` (or trench `0.6m × 2–6m × 1.5–2.0m`), layered 50% 40mm metal + 20% 20mm metal + 20% coarse sand + 10% empty splash pad + `15 cm` masonry kerb above ground + perforated slab + `1m × 1m × 1m` sand filter tank near sump. | `Rule 15(a)(vii)` p. 20 & `Annexure-VI` (`G.O.350/2000`) pp. 322–323 |
| `LOGIC-ENV-021` | **Universal On-Site Wastewater Treatment / Sewer Connection** | **ALL buildings** (`irrespective of plot size`) | Must show connection to municipal underground sewer OR on-site treatment system (septic tank with soak-away / twin leach pit / decentralized faecal sludge & wastewater recycling per **NBC 2016**). | `G.O.Ms.No. 62/2020` Amend-II (`Rule 15(c)`), p. 1 |
| `LOGIC-ENV-022` | **Full Sewage Treatment Plant (STP) & Solid Waste System** | `site_area_sqm >= 10000.0` *(or BUA ≥10,000 sq.m; Commercial / Industrial / Residential)* | Must include full **Sewage Treatment Plant (STP)** plan bringing discharge within TGPCB parameters + complete on-site segregation, collection & disposal facility under **Solid Waste Management Rules, 2016**! *(Also HMWSSB Water Feasibility NOC where applicable; >50 Acres = Zero Discharge per `G.O.33/2013` p. 19).* | `G.O.Ms.No. 135` dt 12-05-2017 (`Rule 15(c)`), p. 1 |
| `LOGIC-ENV-023` | **Solar Water Heating, Outdoor Solar Lighting & Water Recycling** | `Group Housing >= 100 units` **OR** `occupancy IN ["NURSING_HOME", "HOSPITAL", "HOTEL"]` | Mandatory **Solar Water Heating System** + **Solar Outdoor/Common Lighting System** + **Bank Guarantee** submitted to Sanctioning Authority (`Rule 15(a)(xi)`) + **Water Recycling System** (`Rule 15(a)(xii)`). *(Note: Voluntarily installing solar + RWH/recycling earns **10% + 10% = 20% Property Tax Rebate** under `Rule 22` p. 26!)* | `Rule 15(a)(xi)–(xii)` p. 21 & `Rule 22` p. 26, `G.O.168` |
| `LOGIC-ENV-024` | **Group Housing Common Amenities Block (`Clubhouse / Creche / Shops`)** | `Group Housing >= 100 dwelling units` | Mandatory common amenities space (convenient shopping, committee hall/clubhouse, creche, gym) = **`up to 3% of Total BUA OR 50,000 sq.ft (4,645.15 sq.m), whichever is LOWER`** *(amended by `G.O.7/2016` Amend-15, pp. 4–5 from 2012's uncapped "minimum 3%")*! **MUST be a separate Amenities Block** if project has multiple residential blocks (allowed in same block ONLY if single apartment block!). | `Rule 15(a)(x)` as substituted by `G.O.7/2016` Amend-15, pp. 4–5 |
| `LOGIC-ENV-025` | **Telangana Energy Conservation Building Code (TS-ECBC)** | Commercial / Non-Residential with **Connected Load `>= 100 kW` OR Contract Demand `>= 120 kVA`** *(or conditioned area threshold per `G.O.30/2014`)* | Mandatory **ECBC Compliance Certificate** covering building envelope U-values (roof/wall/glazing SHGC), HVAC efficiency, lighting power density (LPD), and electrical power factor from empanelled ECBC Third-Party Assessor! | `G.O.Ms.No. 30` dt 28-01-2014 (`78 pages`) |
| `LOGIC-ENV-026` | **C&D Waste Disposal & WALTA Tree-Felling NOCs** | • Demolition/excavation in CURE<br>• Felling existing trees on site | • Must incorporate GHMC designated C&D Waste Collection Point disposal undertaking (`Cir.No. E-337944/2023/1235`).<br>• Felling **income-generating / WALTA protected trees** -> Prior **Forest Dept Permission** mandatory.<br>• Felling **Toddy palm trees** -> Prior **Excise Dept Permission** mandatory (`BuildNow Departments` Lines 306–310)! | `GHMC Cir. 1235/2023`; `WALTA Act 2002`; `BuildNow Depts` |
