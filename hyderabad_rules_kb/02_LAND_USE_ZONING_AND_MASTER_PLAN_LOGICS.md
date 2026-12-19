# 02 — Land Use, Master Plan Zoning & Special Corridor Logics (Hyderabad 7-Plan Matrix)

> **Primary Legal Sources:**
> - **MCH Core Area Revised Master Plan:** `G.O.Ms.No. 363, MA&UD` dated `21.08.2010`, Pages 4–19 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/16_GOMsNo_363_MA_UD_dt_21082010.pdf))
> - **HMDA Metropolitan Development Plan 2031 (MDP-2031):** `G.O.Ms.No. 33, MA&UD` dated `24.01.2013`, Pages 5–26 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/27_GOMsNo_33_MA_UD_dt_24012013.pdf))
> - **Outer Ring Road Growth Corridor (ORRGC — 1km belt either side of ORR):** `G.O.Ms.No. 470, MA&UD` dated `09.07.2008`, Pages 3–13 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/18_GOMsNo_470_MA_UD_dt_09072008.pdf)) & `G.O.Ms.No. 9, MA&UD` dated `05.01.2016`, Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/22_GOMsNo_9_MA_UD_dt_05012016.pdf))
> - **Commercial Roads Notification:** `G.O.Ms.No. 102, MA&UD` dated `03.07.2021` ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO-102-dt-03-07-2021-declaration-of-commercial-roads.pdf))
> - **Industrial Zone Hostels/Dormitories Amendment:** `G.O.Ms.No. 148, MA&UD` dated `24.09.2024` ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.148_24-09-2024.pdf))
> - **Prohibited High-Rise & Skyscraper Zones:** `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, `Annexure-I & II`, Pages 31–32 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))

---

## 1. Master Plan Selection & Grandfathering Rules (`LOGIC-ZONE-001` to `004`)

* **`LOGIC-ZONE-001` (Master Plan Selector):** Hyderabad is governed by distinct statutory Master Plans depending on plot coordinates:
  1. **Erstwhile MCH Core Area (172 sq.km inner core):** Governed by `G.O.Ms.No. 363/2010`.
  2. **Cyberabad Development Authority (CDA) Area (Madhapur, Gachibowli, Kondapur, Raidurg, Nanakramguda, Manikonda):** Governed by `G.O.Ms.No. 538/2001` + `G.O.168/2012`.
  3. **Erstwhile HUDA Inside ORR (non-MCH, outside ORRGC):** Governed by `G.O.Ms.No. 288/2008` + `G.O.526/2008`.
  4. **ORR Growth Corridor (ORRGC — 1.0 km belt on either side from outer edge of ORR RoW, 330 sq.km):** Governed by `G.O.Ms.No. 470/2008` (`Section A(1)(iii)` of `G.O.33/2013` p. 6 explicitly preserves `G.O.470/2008` zoning inside ORRGC!).
  5. **Erstwhile HADA Area Outside ORRGC (185 sq.km around Shamshabad Airport):** Governed by `G.O.Ms.No. 287/2008` + `G.O.527/2008` (`G.O.33/2013` p. 6).
  6. **HMDA Extended Area + HUDA Outside ORRGC + Bhongir + Sangareddy (~5,450+ sq.km):** Governed by **MDP-2031 (`G.O.Ms.No. 33/2013`)**.
* **`LOGIC-ZONE-002` (Zoning Supremacy Rule — `G.O.363/2010` Page 5 & `G.O.33/2013` Page 26):**
  * `IF zoning_regulation_limit != building_rule_168_limit THEN active_limit = MORE_RESTRICTIVE_ZONING_STIPULATION` (Zoning regulations prevail over general building rules on permitted use, zone height caps, and ground coverage caps!).
* **`LOGIC-ZONE-003` (Approved Layout & Prior CLU Grandfathering — `G.O.33/2013` Clause 4, Page 6):**
  * `IF plot.has_prior_hmda_dtcp_approved_layout == True OR plot.has_prior_govt_clu_order == True:` -> Prior approved land use continues to prevail irrespective of the zone proposed in MDP-2031!
* **`LOGIC-ZONE-004` (Protected Zones — Absolute Ban on Change of Land Use — `G.O.33/2013` Note on Page 7):**
  * `IF plot.zone IN ["WATER_BODY", "GREEN_BUFFER_AROUND_WATER_BODY", "FOREST", "BIO_CONSERVATION_S3"]:`
    * **HARD REJECT CLU / COMMERCIAL / URBAN LAYOUT:** Designated as `PROTECTED ZONE`; **NO Change of Land Use (CLU)** is legally permissible!

---

## 2. Land-Use Compatibility & Conditional Threshold Logics

### A. Erstwhile MCH Core Area (`G.O.Ms.No. 363/2010`, Pages 5–13)

| Zone | Proposed Building / Activity | Deterministic Conditional Logic (`PASS` / `FAIL`) | Page Ref |
| :--- | :--- | :--- | :---: |
| **Core Residential Zone** | Apartment / Individual House | `PASS` (subject to road width & setbacks). | p. 5 |
| **Core Residential Zone** | Convenient Shop | `PASS IF total_shop_area_sqm <= 20.0 ELSE FAIL("Convenient shop in MCH Residential Zone cannot exceed 20 sq.m unless on notified commercial road.")` | p. 5 |
| **Core Residential Zone** | Doctor Clinic / Advocate / Architect Office | `PASS IF office_area_sqm <= 40.0 AND in_independent_residential_premises == True ELSE FAIL("Professional office in Residential Zone capped at 40 sq.m.")` | p. 5 |
| **Core Residential Zone** | Auditorium | `PASS IF plot_area_sqm > 1000.0 AND road_width_m >= 18.0 ELSE FAIL("Auditorium in Core Residential Zone requires plot > 1000 sq.m and road >= 18m.")` | p. 5 |
| **Core Residential Zone** | Nursing Home / Hospital | `PASS IF hospital_beds <= 20 AND plot_area_sqm > 500.0 AND road_width_m >= 18.0 ELSE FAIL("Hospitals >20 beds are PROHIBITED in MCH Residential Zone; <=20 beds require plot >500 sq.m and road >=18m.")` | pp. 5–6 |
| **Core Residential Zone** | School / Junior or Degree College | `PASS IF road_width_m >= 18.0 AND NOT is_engineering_medical_polytechnic ELSE FAIL("General schools/colleges require >=18m road; Engineering/Medical/Polytechnic prohibited in Core Residential Zone.")` | pp. 5–6 |
| **Core Residential Zone** | Petrol / Fuel Pump | `PASS IF road_width_m >= 18.0 AND ((has_service_station == False AND plot_area_sqm > 500.0) OR (has_service_station == True AND plot_area_sqm >= 1000.0))` | p. 6 |
| **Core Residential Zone** | Restaurant / Eating Place / Warehouse / Function Hall | **`FAIL` (Explicitly PROHIBITED in Core Residential Zone unless plot abuts a Notified Commercial Road under `G.O.766/2007` or `G.O.102/2021` with commercial impact/conversion fee paid!)** | pp. 5–7 |
| **Core Commercial Zone** | Hotel / Mall / Multiplex / Office / IT | `PASS` (Health facilities permitted up to **max 200 beds**; Function Hall / Kalyana Mandapam requires `plot_area_sqm > 1000.0 AND road_width_m >= 18.0`). | p. 7 |
| **Core Commercial Zone** | Mixed-Use Residential + Shops | `PASS IF (residential_bua_sqm / total_bua_sqm) <= 0.40 ELSE FAIL("In MCH Commercial Use Zone, residential component in mixed-use premises cannot exceed 40% of total built-up area.")` | p. 7 |
| **TOD Zone (300m either side of Metro/MRTS)** | Multiple Use Incentive | `PASS IF road_width_m >= 12.0 AND front_building_line_along_mrts_m >= 6.0 AND ((ghmc_circle IN [4,5] AND plot_area_sqm >= 500) OR (ghmc_circle IN [8,9,18] AND plot_area_sqm >= 1000) OR (ghmc_circle IN [7,10] AND plot_area_sqm >= 2000))` | pp. 8–9 |
| **Public/Semi-Public & Work Center Zone** | Redevelopment / Large Project (`>= 4000 sq.m`) | `IF plot_area_sqm >= 4000.0:` MUST leave **15% of total site extent as open-to-sky single block** OVER AND ABOVE mandatory setbacks, AND hand over **5% of total BUA or 10% of plot area** free of cost to GHMC! *(Plus in Work Center Zone: Schools abutting existing industry require a **15m green buffer**).* | pp. 11–12 |

---

### B. HMDA Metropolitan Development Plan 2031 (`G.O.Ms.No. 33/2013`, Pages 6–17)

| MDP-2031 Zone | Height & Coverage Caps | Key Conditional Use Rules (`IF ... THEN ...`) | Page Ref |
| :--- | :--- | :--- | :---: |
| **`R1` & `R2` (Contiguous Urban & Urban Nodes)** | No zone height cap (governed by G.O.168 Table-III / Table-IV) | • **Hotels:** `PASS IF plot_area_sqm > 2000.0 AND road_width_m >= 18.0 ELSE FAIL` (Note: Guest houses/hostels permitted without 2000 sq.m floor).<br>• **Cinema Halls & Function Halls:** `PASS IF plot_area_sqm > 3000.0 AND road_width_m >= 18.0 ELSE FAIL`.<br>• **Health Facilities:** Max `20 beds` in R1/R2 (`>20 beds` requires Commercial / Public-Semi-Public / Multiple Use Zone!).<br>• **Automatic Multiple-Use Upgrade (`Page 15`):** `IF plot_area_sqm >= 4000.0 AND proposed_masterplan_road_width_m >= 30.0 THEN Multiple Use Zone activities permitted!` | pp. 8–9, 15 |
| **`R3` (Urban Centers)** | **Max Height = `15.0m` (Residential), `18.0m` (Non-Residential)** | • Function Halls require `plot_area_sqm > 3000.0 AND road_width_m >= 18.0`.<br>• **Hotels & Cinema Halls & IT/ITES:** NOT in R3 permitted list -> `FAIL` unless Multiple-Use / CLU obtained.<br>• `IF proposed_height_m > 15.0 (Res) OR > 18.0 (Non-Res) THEN FAIL("Exceeds R3 Zone statutory height cap.")` | pp. 9–10 |
| **`R4` (Gramakantam + 300m Natural Expansion Belt, excl. Bio-Conservation)** | **Max Height = `10.0m` (ALL Residential & Non-Residential)** | • `IF proposed_height_m > 10.0 THEN FAIL("Exceeds R4 Gramakantam + 300m belt maximum height limit of 10.0m under G.O.Ms.No.33/2013 Section 1.2.3.")`<br>• Permitted: Residences, banks, clinics, schools, retail shops, restaurants, repair shops, domestic stables (≤5 animals). Apartments >10m / Malls / Hotels / Industries = `FAIL`. | pp. 6, 10 |
| **`PERI_URBAN` Zone** | **Max Height = `15.0m` (Residential), `18.0m` (Non-Residential)** + **Strict Ground Coverage Caps!** | • **Residential Buildings:** `PASS IF ground_coverage_pct <= 25.0 AND height_m <= 15.0 ELSE FAIL("Peri-Urban Residential ground coverage cannot exceed 25% and height cannot exceed 15m.")`<br>• **Educational Institutions & Film Studios:** `PASS IF plot_area_acres >= 10.0 AND ground_coverage_pct <= 15.0 AND height_m <= 18.0`<br>• **Holiday Resorts:** `PASS IF plot_area_acres >= 10.0 AND ground_coverage_pct <= 10.0 AND height_m <= 18.0`<br>• **Function Halls:** `PASS IF plot_area_sqm > 3000.0 AND road_width_m >= 18.0 AND height_m <= 18.0`<br>• **Picnic Huts / Libraries / Swimming Pools / Sports Restaurants:** Max `5%` ground coverage / BUA! | pp. 10–11 |
| **`COMMERCIAL` Zone** | Governed by G.O.168 Table-III(C) / Table-IV | • Permits all R1–R4 uses, Hotels (any plot size satisfying road/setback rules), Malls, Multiplexes, IT/ITES, Hospitals up to **200 beds**, Function Halls (`plot >= 3000 sq.m & road >= 18m`), Warehouses, Non-polluting light industries.<br>• **Highway Special Commercial Belt (90m depth along Highways/Ring/Radial Roads, p. 12):** Conditional! `PASS ONLY IF` applicant gifts road-widening land free of cost + constructs service road at own cost + takes access ONLY via service road! | pp. 11–12 |
| **`MANUFACTURING` (Industrial) Zone** | Governed by G.O.143/144 Table-III(A)/(B) & Table-IV | • Permits non-obnoxious/non-hazardous industries (TSPCB list), IT/ITES, cold storage, warehouses.<br>• **AMENDMENT OVERRIDE (`G.O.Ms.No. 148` dt 24.09.2024):** Original `G.O.33/2013` Table 1.6 (p. 13) prohibited *"Hotels and Hostels"* in Manufacturing Zone. **`G.O.Ms.No. 148/2024` AMENDED GHMC & HMDA Zoning Regulations to PERMIT Hostels and Dormitories in Industrial Zones!** (Hotels, general residential apartments, and schools/colleges remain prohibited). | p. 13 + `G.O.148/2024` |
| **`PUBLIC_SEMI_PUBLIC` Zone** | Governed by G.O.168 | • Permits Hospitals (no 200-bed cap), Schools/Universities, Govt offices, Function halls, Utilities, **Hotels on plots > 1000 sq.m** (`p. 14`), Staff housing incidental to main use. General private commercial/residential = `FAIL` (and if specifically reserved for a named facility, no other use allowed). | p. 14 |
| **`RECREATION_OPEN_SPACE` Zone** | Max `2%` to `10%` coverage | • Dedicated Parks/Playgrounds = **0% private construction (`HARD REJECT`)**.<br>• General Recreation Zone: Ancillary structures/picnic huts/libraries/pools `≤ 2%` coverage; Holiday resorts `≥ 10 acres` & `≤ 5%` coverage; Film studios `≥ 10 acres` & `≤ 10%` coverage. | pp. 15–16 |
| **`CONSERVATION` (Agriculture) Zone** | **Layouts Prohibited** (`BuildNow FAQ` Line 231) | • **Farmhouse / Rural Dwelling:** `PASS IF plot_area_hectares >= 1.0 (10,000 sq.m) AND ground_coverage_pct <= 1.0 ELSE FAIL("In Conservation/Agriculture Zone, layouts and regular buildings are prohibited; only farm dwellings on >=1 Hectare with <=1% ground coverage are allowed.")`<br>• **Integrated Township Exception (`Section 3.2`, p. 25):** Permitted ONLY if `site_area_hectares >= 100.0 (250 Acres) AND access_road_width_ft >= 80 (24m)` with Govt/HMDA approval! | pp. 16–17, 25 |

---

## 3. Outer Ring Road Growth Corridor (ORRGC — 1 km Belt) Special Rules (`G.O.Ms.No. 470/2008`, Pages 3–11)

Applies whenever `plot.distance_from_orr_outer_row_edge_m <= 1000.0` (`SDZ-1` = inside/city-side of ORR; `SDZ-2` = outside/away-from-city side of ORR):

1. **`LOGIC-ORR-001` (No New Industries & Commercial Road Floor — Reg 3, p. 4):**
   * New industries or expansion of existing industries = **`FAIL`**.
   * Commercial activity = `PASS IF road_width_m >= 18.0 ELSE FAIL("Within ORR Growth Corridor (1km belt), commercial activity is permitted ONLY on roads 18m wide and above.")`
2. **`LOGIC-ORR-002` (Minimum Independent Plot Size — Reg 4, p. 5):**
   * For Apartment Complexes and ALL Non-Residential buildings in ORRGC:
   * `PASS IF plot_area_sqm >= 1000.0 AND road_width_m >= 12.2 ELSE FAIL("In ORR Growth Corridor, minimum plot size for apartments and non-residential buildings is 1000 sq.m with >=12.2m (40ft) road.")`
3. **`LOGIC-ORR-003` (15m Mandatory ORR Buffer & Direct Access Ban — Reg 6, p. 6):**
   * If plot directly abuts ORR Right-of-Way:
   * `front_setback_from_orr_row_m >= 15.0` (Mandatory open buffer planted with ≥2 rows of thick foliage trees; **ZERO projections, ZERO ramps, ZERO stairs, ZERO transformers, ZERO hoardings**, and **NO direct vehicular access onto ORR service road**!).
4. **`LOGIC-ORR-004` (Common Building Lines in ORRGC — Reg 7, p. 6):**
   * Plot abutting ORR or Radial Road inside ORRGC -> `front_setback_m >= 10.0` (access ONLY via service road at designated points).
   * Plot abutting `30m` wide road inside ORRGC -> `front_setback_m >= 9.0`.
   * Plot abutting `36m` wide road inside ORRGC -> `front_setback_m >= 7.0`.
   * *(Notice the classic regulatory quirk: in ORRGC Reg 7(ii)-(iii), a 30m road requires a 9m building line while a 36m road requires 7m, AND if High-Rise Table-2 requires more, the higher setback governs!)*
5. **`LOGIC-ORR-005` (ORRGC High-Rise Setback Add-On vs G.O.168 — Reg 10 Table 2, p. 8 vs `G.O.33/2013` Preamble 3(d) p. 5):**
   * *Conflict Note:* `G.O.470/2008` Table-2 prescribed 1m higher setbacks (e.g., 8m at 18–21m, 9m at 21–24m) than `G.O.168/2012` Table-IV (7m, 8m), whereas `G.O.33/2013` Preamble 3(d) (p. 5) & `Rule 1(c)` of `G.O.168/2012` (p. 2) modified conflicting building stipulations to `G.O.168` & amendments while keeping ORRGC land-use & common building lines (`15m` ORR buffer, `10m` radial building line). Flag if a design satisfies `G.O.168` Table-IV (`7m`) but falls short of `G.O.470` Common Building Line (`10m`/`15m`).
6. **`LOGIC-ORR-006` (10+ Acre Projects 5% Land Surrender — Reg 19, p. 11):**
   * `IF plot.in_orrgc AND plot_area_acres >= 10.0 AND application_type != "LAYOUT":` Developer MUST reserve and hand over **5% of land free of cost to HMDA** for special purposes!

---

## 4. Prohibited High-Rise Zones vs. Mandatory Skyscraper Zones (`G.O.Ms.No. 168`, Pages 31–32)

### A. Areas Prohibited for High-Rise Buildings (`Annexure-II`, Pages 31–32) (`LOGIC-ZONE-020`)
* **Rule:** High-Rise buildings (`height >= 21.0m` per `G.O.95/2026`, or `>18m` without TDR in restricted areas) are **PROHIBITED** in:
  1. All Old / Congested / Abadi / Gramakantam / Slum areas listed in `Annexure-I` (Mustaidpura, Dhulpet, Goshamahal, Chanchalguda, Old Malakpet, Dabirpura, Saidabad, Yakutpura, Madinabazar, Ladbazar, Charminar Wards 20–23, Mogulpura, Falaknuma Ward 19 Blk 4, Golconda Fort Ward 9, General Bazar, Monda Market, etc.).
  2. Specific `Annexure-II` Wards/Blocks in Hyderabad & Secunderabad Divisions (parts of Kavadiguda, Nallakunta, Sultanbazar, Koti, Begumbazar, Mallepally, Marredpally, Sitaphalmandi, Lalapet, Malkajgiri old area, Kukatpally APHB Ph I & II, etc.) — **EXCEPTION (`Page 32 Line 2692`):** *In Erstwhile MCH Area, plots **abutting 30m and above roads** are EXEMPT from the Annexure-II High-Rise prohibition (EXCEPT in Outside-MCH categories: Village Settlements, G.O.111 catchment, 1km from Shamshabad Airport boundary, and 1km from Defense Airports/Establishments, where the ban is absolute!).*

### B. Skyscraper Zone — Minimum Height Floor! (`Annexure-II Clause 4`, Page 32) (`LOGIC-ZONE-021`)
* Most people only check *maximum* height—few realize Hyderabad has a **Skyscraper Zone** (`Gachibowli–Raidurg–Khajaguda–Manikonda`, `Kollur–Velimella–Nanakramguda–Gopanpalli`, `Nallagandla–Tellapur`, `Miyapur–Aminpur–Sultanpur`, `500m along ORR outside G.O.111`, `29 Radial Roads`, `Inner Ring Road outside MCH`, `1km from MMTS outside Annexure-II`) where for Skyscraper-category permissions:
  * **Minimum Building Height:** `>= 12 floors (36.0m)`
  * **Minimum Plot Size:** `>= 4000.0 sq.m`
  * **Minimum Approach Road Width:** `>= 24.0m`
