# 09 — Fire & Life Safety (Oct 2026 Revision), NBC Interior Standards, High-Rise Hospitals & Barrier-Free Accessibility Logics

> **Primary Legal Sources:**
> - **October 2026 Fire NOC Revision:** Telangana Fire, Disaster Response, Emergency & Civil Defence Dept. **`Circular Memo Rc.No. 3455/MSB/2026`** dated **`07.10.2026`** (amending Residential Fire NOC threshold, FCC/Fire Towers & Basement DG Louvres)
> - **Telangana Fire Service Act, 1999 (Section 13)** & `G.O.Ms.No. 168/2012` **Rule 5(f)(xv)** (p. 11), **Rule 7(a)(vi)** (p. 13), **Rule 15(a)–(b)** (pp. 20–21), **Rule 26(e)** (p. 28) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - **NBC 2016 & IGBC Incorporation:** `G.O.Ms.No. 50, MA&UD` dated `22.04.2019`, Amendment-1 & 2, Page 1 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/4_GOMsNo_50_MA_UD_dt_22042019.pdf))
> - **High-Rise Hospital Rules (`> 30m`):** `G.O.Ms.No. 2` dated `03.01.2011` (`Annexure-IV` of `G.O.168`, Pages 288–311)
> - **Barrier-Free / Specially Enabled Rules:** `Annexure-V` of `G.O.168`, Pages 312–321 (`Rule 15(a)(v)` & `Rule 26(f)`)

---

## 1. Provisional Fire NOC Trigger Matrix — **Updated for October 7, 2026 Revision!** (`LOGIC-FIRE-001` to `006`)

> **MAJOR LATE-2026 CONFLICT CAUGHT:** Both `G.O.168 Rule 5(f)(xv)` (2012) and BuildNow's static `/departments/` HTML page STILL state `18m` for Residential buildings. However, effective **07 October 2026**, **`TGFD Circular Memo Rc.No. 3455/MSB/2026`** raised the Residential Apartment Provisional Fire NOC trigger to **`24.0 meters and above`** for fresh applications!

```python
# INPUTS:
#   proposal.occupancy
#   proposal.total_physical_height_m  # Total height measured from ground/abutting road (Rule 2(e))
#   plot.area_sqm
#   proposal.application_date  # YYYY-MM-DD

# LOGIC-FIRE-001: Residential Buildings (Apartments / Group Housing / Individual Residential)
IF proposal.occupancy IN ["RESIDENTIAL_APARTMENT", "INDIVIDUAL_RESIDENTIAL", "GROUP_HOUSING"]:
    IF proposal.application_date >= "2026-10-07":
        # TGFD Circular Memo Rc.No. 3455/MSB/2026 dt 07-10-2026:
        fire_noc_required = (proposal.total_physical_height_m >= 24.0)
    ELSE:
        # Legacy pre-07-10-2026 threshold (Rule 5(f)(xv) / Sec 13 Fire Service Act):
        fire_noc_required = (proposal.total_physical_height_m > 18.0)

# LOGIC-FIRE-002: Public Congregation / Assembly / Schools (Educational B-1, Cinema, Function/Marriage Hall, Multiplex, Auditorium)
ELIF proposal.occupancy IN ["SCHOOL_EDUCATIONAL_B1", "CINEMA_THEATRE", "MULTIPLEX", "FUNCTION_HALL", "KALYANA_MANDAPAM", "AUDITORIUM", "ASSEMBLY"]:
    # Rule 5(f)(xv) p. 11 & BuildNow Departments Line 302:
    fire_noc_required = (plot.area_sqm >= 500.0 OR proposal.total_physical_height_m >= 6.0)

# LOGIC-FIRE-003: Commercial, Offices, IT/ITES, Hotels, Hospitals, Colleges (B-2), Malls & Industrial
ELIF proposal.occupancy IN ["COMMERCIAL", "OFFICE", "IT_ITES", "HOTEL", "LODGE", "HOSPITAL", "NURSING_HOME", "COLLEGE_B2", "SHOPPING_MALL", "INDUSTRIAL"]:
    # Rule 5(f)(xv) p. 11 & Sec 13 Telangana Fire Service Act 1999:
    fire_noc_required = (proposal.total_physical_height_m >= 15.0)

IF fire_noc_required == True AND NOT has_doc("PROVISIONAL_FIRE_NOC_OR_FIRE_DRAWINGS_FOR_REFERRAL"):
    FAIL_OR_FLAG_REFERRAL(
        "Prior Provisional Fire NOC from DG, Telangana Fire, Disaster Response, Emergency & Civil Defence Dept "
        "(14-day single-window SLA) and certified Fire Safety Drawings by a Fire Consultant are MANDATORY."
    )
```

---

## 2. Core Fire & Life-Safety Engineering Checks (`NBC 2016 Part-4` + `Rule 15(b)` + `Rc.No. 3455/MSB/2026`) (`LOGIC-FIRE-010` to `022`)

1. **`LOGIC-FIRE-010` (Dedicated Fire Escape Staircase & Fire Lift — `Rule 15(b)(i)`, Page 21):**
   * For ALL High-Rise buildings (`≥21m`): In addition to regular passenger staircases and lifts, **at least `1` dedicated Fire Escape Staircase AND `1` Fire Lift** (with fireman's switch, 2-hr fire-rated lobby doors, and standby DG backup) are MANDATORY!
2. **`LOGIC-FIRE-011` (Fire Command Centre [FCC] & Fire Towers at `≥ 24m` — `Rc.No. 3455/MSB/2026` & `NBC Part-4`):**
   * `IF proposal.total_physical_height_m >= 24.0:`
     * Mandatory **Fire Command Centre (FCC)** at ground floor entrance (`area_sqm >= 9.0`, `min_dimension_m >= 2.44`, `1-hour` fire-rated enclosure barrier).
     * Mandatory **Fire Tower(s)** (pressurized smoke-proof enclosure staircase).
3. **`LOGIC-FIRE-012` (Minimum Staircase Clear Widths — `NBC 2016 Part-4 Clause 4.4 / Rule 15(a)(vi)`):**
   * Residential (Individual / small low-rise): `>= 1.00 m`; Multi-family Residential Apartments / Hostels / Hotels: `>= 1.25 m` (`1.50 m` for high-rise/large hotels); Educational / Commercial / Business / Industrial: `>= 1.50 m`; **Assembly (Multiplex, Cinema, Function Hall, Mall) & Hospitals: `>= 2.00 m`**!
   * Minimum clear headroom in escape passages/corridors: **`>= 2.10 m` (`2100 mm`)**.
4. **`LOGIC-FIRE-013` (Maximum Travel Distance to Nearest Exit Staircase — `NBC Part-4 Table 5`):**
   * Residential (`Group A`) & Business/Office (`Group E`) & Mercantile (`Group F`, sprinklered): typically `22.5 m` (unsprinklered) / `30.0 m` (`45.0 m` in sprinklered type-1/2 business/hospital smoke compartments); Institutional/Hospital (`Group C`): `22.5 m` (`45.0 m` to smoke barrier door in sprinklered high-rise hospital); Assembly (`Group D`): `30.0 m`; Hazardous (`Group J`): `22.5 m`.
   * **Minimum 2 Independent Exits per Floor** whenever floor occupant load `> 20–50` or high-rise (`≥15m/21m`).
5. **`LOGIC-FIRE-014` (Refuge Areas in Tall Buildings — `NBC 2016 Part-4`):**
   * Required for buildings **`> 24.0 m` height** (at/near `24m` and every `15m` interval thereafter, i.e., `~24m, 39m, 54m, 69m, 84m...`; or cantilevered/peripheral/designated fire-compartment refuge area `>= 0.3 sq.m/person` or `>= 15 sq.m` per NBC occupancy rules — MUST be kept 100% vacant and never locked/merged into flats!).
6. **`LOGIC-FIRE-015` (Fire Tender Driveway, Turning Radius & Load Capacity — `Rule 16(b)` / `G.O.103/2021` / `NBC Part-4`):**
   * Clear unobstructed hard-paved fire driveway capable of bearing **45-ton hydraulic fire tender**: width **`>= 7.0 m`** (`9.0 m` for podium towers `>55m`), turning radius **`>= 12.0 m`** (`<=55m` ht) or **`>= 14.0 m`** (`>55m` ht), clear gate/arch headroom **`>= 4.5 m`**!
7. **`LOGIC-FIRE-016` (Basement Electrical Transformer, DG Room & Smoke Extraction — `Annexure-IV` pp. 307–308 & `Rc.No. 3455/MSB/2026`):**
   * **Oil-filled transformer in basement = `HARD_FAIL`!** Only **Dry-Type Transformer** enclosed in `2-hour` fire-rated walls + `CO2` suppression is permitted in basements!
   * **Basement DG Room Louvres (`Rc.No. 3455/MSB/2026` Oct 2026):** Louvres permitted ONLY above a minimum **`1.0m` high wall with `2-hour` fire-resistance rating**.
   * **Basement Mechanical Smoke Extractors:** Must deliver **`>= 30 Air Changes per Hour (ACH)`** in fire mode, with independent exhaust ducts per basement level!
8. **`LOGIC-FIRE-017` (Static Fire Water Storage Tanks & Pumps — `NBC Part-4 Table 7` / `Annexure-III` p. 284 / `Annexure-IV` p. 304):**
   * Multiplexes (`Annexure-III` p. 284): Underground fire tank **`>= 2,00,000 Liters`**, Terrace tank **`>= 20,000 Liters`**, `2` Electric Main Pumps (`2850 LPM`), `1` Standby Diesel Pump (`2850 LPM`), `1` Jockey Pump (`180 LPM`), 100% Automatic Sprinklers.
   * High-Rise Hospitals **`> 30m`** (`Annexure-IV` Pages 304–311): Underground fire tank **`>= 4,00,000 Liters`**, Terrace tank **`>= 1,00,000 Liters`**, **Refuge Floor at `30.0m` (`max 2.5m` ht)** + Refuge Areas at `24m, 39m, 54m`, **4-bed stretcher elevators**, **Rooftop Helipad (DGCA/NFPA 418)**, `500 sq.m` (`≤2100 sq.m` smoke barrier) 2-hr compartments, **dedicated `1000 sq.yd` Fire Station with `54m` hydraulic platform**, and 24×7 Station Fire Officer (`>=3 yrs` exp)!
9. **`LOGIC-FIRE-018` (Terrace Swimming Pool Safety — `G.O.Ms.No. 50/2019` Amendment-2, `Rule 15(xiii)`, Page 1):**
   * Terrace swimming pools ARE PERMITTED in Hyderabad (`G.O.50/2019`), **SUBJECT TO** structural dead/seismic load certification + Fire safety clearance!

---

## 3. NBC 2016 Minimum Room Sizes, Heights & IGBC Ventilation (`Rule 15(a)(i), (vi)` + `G.O.50/2019` Amend-1) (`LOGIC-NBC-001` to `005`)

* **`LOGIC-NBC-001` (Habitable Room):** `area_sqm >= 9.5` (if single room; if 2 rooms, first `>= 9.5 sq.m`, second `>= 7.5 sq.m`), `min_width_m >= 2.4` (`2.1m` for second room), `clear_floor_to_ceiling_height_m >= 2.75` (`2.60m` if air-conditioned).
* **`LOGIC-NBC-002` (Kitchen):** `area_sqm >= 5.0` (`4.5 sq.m` without separate store; `7.5 sq.m` combined kitchen-dining), `min_width_m >= 1.8` (`1.5m` without store; `2.1m` kitchen-dining), `clear_height_m >= 2.75`.
* **`LOGIC-NBC-003` (Bathroom & Water Closet [WC]):** Bathroom `>= 1.8 sq.m` (`min width 1.2m`); WC alone `>= 1.1 sq.m` (`min width 0.9m`); Combined Bath + WC `>= 2.8 sq.m` (`min width 1.2m`); `clear_height_m >= 2.10` (`2.20m` NBC 2016).
* **`LOGIC-NBC-004` (Plinth Height Above Surrounding Ground/Road):** `plinth_height_m >= 0.45` (`450 mm`) for habitable ground floor to prevent urban flood ingress.
* **`LOGIC-NBC-005` (Ventilation Standard — `G.O.50/2019` Amendment-1, Page 1):** Window/openable ventilation area of habitable rooms follows **IGBC (Indian Green Building Council) Green Homes norms** (typically `5%–10%` of carpet area depending on daylight/cross-ventilation, relaxed from older rigid NBC ratios!).

---

## 4. Barrier-Free / Specially Enabled Accessibility Logics (`Rule 15(a)(v)`, `Rule 26(f)` & `Annexure-V`, Pages 312–321) (`LOGIC-ACC-001` to `008`)

**Trigger:** **MANDATORY** for **ALL Public, Semi-Public, Commercial, Hotel, Mall, Multiplex, Educational, Hospital & Institutional Buildings** (and verified as a mandatory gate before issuing Occupancy Certificate under `Rule 26(f)`, Page 28!):

| Check ID | Accessibility Feature | Exact Dimensional Requirement (`Annexure-V`, pp. 313–321) | Page Ref |
| :--- | :--- | :--- | :---: |
| `LOGIC-ACC-001` | **Exterior Public Walk** | `width_mm >= 1200` (`1.2 m`), `gradient <= 1:20` (`5%`), non-slip continuous surface without abrupt steps; top door landing `>= 1500 mm` (`900 mm` if door swings away) + `300 mm` past latch edge. | p. 313 |
| `LOGIC-ACC-002` | **Accessible Disabled Parking Bay** | Dedicated bays near entrance: `width >= 3.6 m to 3.8 m` when between two bays (or `>= 3.0 m – 3.3 m` open on one side for wheelchair users; `2.7 m` ambulant disabled); wheel-free path not behind parked cars. | p. 314 |
| `LOGIC-ACC-003` | **Wheelchair Access Ramp** | `slope <= 1:20` (or **max `1:12`** for short run `<= 9.0 m`); `min_width_mm >= 1500` (`1.5 m`); `900 mm` handrails (`760 mm` if children) extending `300 mm` past top & bottom; `1800 mm` top/bottom straight landings; `1500 mm` rest landings every `10–12 m` and at turns; `50 mm` edge kerbs; non-slip colour-contrasted surface. | pp. 314–315 |
| `LOGIC-ACC-004` | **Primary Entrance & Elevator Access** | At least **`1` primary entrance** wheelchair-accessible and level-connected to **at least `1` wheelchair-sized elevator** serving all public floors. | pp. 315, 320 |
| `LOGIC-ACC-005` | **Doorways, Corridors & Thresholds** | `clear_door_width_mm >= 900` (single-effort leaf); `corridor_width_mm >= 1200` for 90° turn; `threshold_height_mm <= 25`; `400 mm` kick-plate; `800 mm` horizontal pull handle. | pp. 315–316 |
| `LOGIC-ACC-006` | **Stairs (Ambulant Disabled)** | `tread_mm ~= 300`, `riser_mm <= 150`, no projecting nosings or open risers, continuous handrails on **BOTH sides** extending `>= 300 mm` top & bottom. | pp. 316–317 |
| `LOGIC-ACC-007` | **Accessible Disabled Toilet (WC Cubicle)** | At least `1` accessible WC cubicle: **`width >= 900 mm × depth >= 1500 mm` (`1600 mm` preferred)** (or NBC universal wheelchair toilet `1500 × 1750 mm`), **outward-swinging door `>= 800 mm`**, WC seat height `500 mm`, side grab rails at `780 mm` (`40 mm` wall clearance), mirror/towel dispenser `<= 910–1000 mm`, insulated under-basin pipes. | p. 318 |
| `LOGIC-ACC-008` | **Controls, Signage & Alarms** | Lift/switch controls at `900–1200 mm` height (`>= 400 mm` from room corners); tactile raised room numbers on left wall at `1500 mm`; **simultaneous Audible + Visual fire warning signals**; corridor overhead clearance `>= 2100 mm`. | pp. 320–321 |
