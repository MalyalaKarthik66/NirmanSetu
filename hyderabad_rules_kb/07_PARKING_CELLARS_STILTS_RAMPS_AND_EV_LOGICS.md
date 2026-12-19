# 07 — Parking Percentages, Cellars, Stilts, Ramps, Driveways & Visitors' Parking Logics

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rule 13 (`Table-V`) & Rule 14**, Pages 17–20 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 143, MA&UD` dated `24.09.2024`, Amendment-6 (**Updated `Table-V` Sl.No. 4 & 5**), Page 4 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.143_24-09-2024.pdf)) & `G.O.Ms.No. 144, MA&UD` dated `24.09.2024`, Amendment-4, Page 2
> - `G.O.Ms.No. 45, MA&UD` dated `05.02.2026`, Clause 5(iii) (GHMC building rules column applies across entire CURE — GHMC, Cyberabad MC & Malkajgiri MC)
> - `G.O.Ms.No. 62, MA&UD` dated `21.03.2020`, Page 1 & `G.O.Ms.No. 49, MA&UD` dated `31.03.2023`, Page 1 (Mandatory EV Charging Infrastructure)

---

## 1. Consolidated 2026 `Table-V` Off-Street Parking Percentage Matrix (`LOGIC-PARK-001` to `003`)

Parking requirement is computed as a **percentage of Qualifying Built-Up Area (BUA)** *(i.e., total habitable/functional floor area across all floors excluding parking floors themselves)*.

| Sl. | Building Occupancy / Activity Category | **CURE Area** (`GHMC`, `Cyberabad MC`, `Malkajgiri MC`) | **Municipalities / NPs / GPs in HMDA Area** (Outside CURE) | Other Municipal Corporations in Telangana | Source & Amendment Note |
| :-: | :--- | :---: | :---: | :---: | :--- |
| **1** | **Multiplexes** (`≥ 3` cinema screens, inclusive of all activity areas) | **`60%`** | **`50%`** | `60%` | `G.O.168` Table-V p. 17 & `G.O.486` p. 286 |
| **2** | **Shopping Malls (`> 4000 sq.m`)** & **IT / ITES Complexes** | **`60%`** | **`50%`** | `50%` | `G.O.168` Table-V p. 18 *(Note: Malls ≤4000 sq.m fall in Sl.No.3 @ 40%!)* |
| **3** | **Hotels, Restaurants, Lodges, Cinema Halls, Business Buildings, Other Commercial Buildings, Kalyana Mandapams / Function Halls, Offices, & All High-Rise Non-Residential Buildings** *(not in Sl. 1–2)* | **`40%`** | **`30%`** | `30%` | `G.O.168` Table-V p. 18 |
| **4** | **Residential Apartment Complexes, Hospitals, Institutional Buildings, Schools, Colleges, Other Educational Buildings & Others** *(excluding Industrial & Godowns as of 24-09-2024!)* | **`30%`** | **`30%`** *(Raised from 20% to 30% by G.O.143/2024 p. 4!)* | `30%` *(Raised from 20% by G.O.143/2024!)* | `G.O.168` p. 18 **AMENDED BY `G.O.Ms.No. 143/2024` p. 4** |
| **5** | **Industrial Buildings & Godowns** *(Newly split from Sl.No. 4 on 24-09-2024!)* | **`15%`** *(Cut from 30% to 15% by G.O.143/2024!)* | **`10%`** *(Cut from 20% to 10%!)* | `10%` | **`G.O.Ms.No. 143/2024` Amend-6, p. 4 & `G.O.144/2024` p. 2** |

### Stilt-Deemed-Compliance Exception & Visitors' Parking Add-On (`LOGIC-PARK-002` to `004`)
* **`LOGIC-PARK-002` (Residential Plot `≤ 750 sq.m` Full-Stilt Exemption — `Rule 13(c)(iv)`, Page 19):**
  * `IF occupancy == "RESIDENTIAL_APARTMENT" AND net_plot_area_sqm <= 750.0 AND entire_stilt_floor_left_for_parking == True:`
  * **`PASS`!** Parking requirement is **statutorily deemed to be met** even if `stilt_parking_area < 0.30 * total_residential_bua`! *(Note: Does NOT apply to Commercial buildings or plots `> 750 sq.m`!)*
* **`LOGIC-PARK-003` (Mandatory 10% Visitors' Parking — `Rule 13(c)(xii)`, Page 19):**
  * `required_visitors_parking_sqm = 0.10 * required_table_v_parking_area_sqm` (earmarked & open to visitors on ground/stilt/surface).
  * *Where can Visitors' Parking be placed?* Allowed inside mandatory side/rear setbacks (NEVER front setback!) **ONLY IF** `side_or_rear_setback_m > 6.0` (excluding green strip) **AND** `proposal.uses_setback_transfer == False`!
  * `IF visitors_parking_placed_in_front_setback OR (visitors_parking_in_side_setback AND (setback_m <= 6.0 OR uses_setback_transfer == True)):` -> **`FAIL`**.
* **`LOGIC-PARK-004` (Mixed-Use Proportional Parking Calculation):**
  * For Mixed-Use buildings (e.g., Retail/Restaurant floors + Residential Apartments or Office + Multiplex), required parking is computed **component-wise**:
  * `total_required_parking_sqm = SUM(component_bua_sqm * component_table_v_pct)`
  * *(Two-tier mechanical stack parking / car lifts multiply qualifying bay area accordingly per `Rule 13(b)(vi)` p. 18 provided clear floor height `>= 4.5m` per `Rule 5(c)` p. 10!)*

---

## 2. Cellar (Basement), Stilt, Ramp & Driveway Geometric Logics (`Rule 13(b)–(c)`, Pages 18–19) (`LOGIC-PARK-010` to `020`)

| Rule ID | Geometric / Engineering Parameter | Exact Deterministic Condition (`PASS` / `FAIL`) | Citation |
| :--- | :--- | :--- | :--- |
| `LOGIC-PARK-010` | **Minimum Plot Size for Cellar / Basement** | • **General Rule:** `net_plot_area_sqm >= 750.0` (`1 Cellar` for `750–1000 sq.m`; `2 Cellars` for `1000–2500 sq.m`; `≥2 Cellars` for `>2500 sq.m` per Table-III; Note Commercial `Table-III(C)` allows `1 Cellar` up to `2000 sq.m` and `2 Cellars` for `2000–4000 sq.m`).<br>• **Commercial `500–750 sq.m` Exception (`Rule 5(d)` p. 10):** 1 Cellar permissible for **Commercial buildings** in `500–750 sq.m` plots subject to ground feasibility & Table-V fulfillment.<br>• **Road-Widening `<750 sq.m` Exception (`Rule 16(d)` p. 22):** Cellar may be allowed as a road-widening concession if feasible on ground.<br>• **Podium Basement Cap (`G.O.103/2021` p. 2):** If Podium is built, max `3` basements (Commercial) and `2` basements (Residential). | `Rule 13(b)(i)` p. 18; `Rule 5(d)` p. 10; `Rule 16(d)` p. 22; `G.O.103` p. 2 |
| `LOGIC-PARK-011` | **Cellar Property-Line Setback & Multi-Cellar Step-Back!** | Minimum distance from Plot Boundary to Cellar Retaining Wall (`Rule 13(c)(x)`, pp. 19–20):<br>• `plot_area_sqm <= 1000.0`: **`1.5 m` + `0.5 m × (num_cellars - 1)`**<br>• `1000.0 < plot_area_sqm <= 2000.0`: **`2.0 m` + `0.5 m × (num_cellars - 1)`**<br>• `plot_area_sqm > 2000.0`: **`3.0 m` + `0.5 m × (num_cellars - 1)`**<br>*(Override if Podium exists: `cellar_setback_m == podium_setback_m` [`7.0m` or `9.0m`] per `G.O.103/2021` `Rule 7(b)(viii)` p. 2!)* | `Rule 13(c)(x)`, `G.O.168` pp. 19–20; `G.O.103` p. 2 |
| `LOGIC-PARK-012` | **Cellar Natural Ventilation Area** | `each_cellar_ventilation_opening_area_sqm >= 0.025 * cellar_floor_area_sqm` (**`>= 2.5%`** of each cellar floor area) AND zero habitable rooms! | `Rule 13(c)(iii)`, `G.O.168` p. 18 |
| `LOGIC-PARK-013` | **Cellar Utilities / Plant Room Cap** | `cellar_utilities_area_sqm (AC plant, DG, STP, Electrical, Laundry) <= 0.10 * cellar_floor_area_sqm` (**`<= 10.0%`**). *(Note: Only **Dry-Type Transformers** allowed in basements; DG room louvres require 1m 2-hr fire wall per `Rc.No.3455/MSB/2026`).* | `Rule 13(c)(xi)`, `G.O.168` p. 20 |
| `LOGIC-PARK-014` | **Stilt Watchman Room & Toilets Cap** | Max **`1` watchman room + `2` WCs** with combined BUA **`<= 25.0 sq.m`** on stilt floor (must be common facility; for plots `>750 sq.m`, allowed ONLY after meeting full Table-V parking net of the 25 sq.m!). Any shop/office/partition/rolling shutter in stilt = **`HARD_FAIL`**. | `Rule 13(c)(i), (vi)`, `G.O.168` pp. 18–19 |
| `LOGIC-PARK-015` | **Vehicular Ramps Width, Count, Slope & Setback Ban!** | For basement or upper-floor parking (unless accessed via car lifts):<br>• **Width & Count:** `(num_ramps >= 2 AND min_ramp_width_m >= 3.6)` **OR** `(num_ramps >= 1 AND min_ramp_width_m >= 5.4)` *(High-Rise Hospitals `>30m` MUST have **2 separate entry/exit ramps** per `Annexure-IV` Clause 19(c) p. 309!)*.<br>• **Slope:** `ramp_slope_ratio <= 1/8` (`<= 12.5%`; i.e. `slope_denominator >= 8.0`).<br>• **Location Ban:** Ramps are **PROHIBITED in Front Setback / Building Line** and prohibited in side/rear setbacks **UNLESS `>= 7.0m` clear unobstructed fire driveway** remains after the ramp! | `Rule 13(c)(vii)`, `G.O.168` p. 19 |
| `LOGIC-PARK-016` | **Driveway & Stilt Pillar Clearance** | • Standard vehicular driveway width: **`>= 4.5 m`** (`Rule 13(c)(viii)`).<br>• Where permissible building setback `< 4.6m`, stilt column/pillar spacing MUST leave **`>= 3.6 m` clear vehicular movement width excluding 1m greenery** (`Rule 13(c)(ix)`). | `Rule 13(c)(viii)-(ix)`, `G.O.168` p. 19 |
| `LOGIC-PARK-017` | **Mandatory EV Charging Infrastructure** | Required in **ALL buildings EXCEPT Individual Residential Houses** (`G.O.62/2020` Rule 15(d) p. 1 & `G.O.49/2023` Rule 15(f) p. 1 complying with CEA & Ministry of Power EV Charging Guidelines). Missing EV charging bay/load plan in apartments/commercial/hotel = **`FAIL`**. | `G.O.62/2020` p. 1; `G.O.49/2023` p. 1 |
| `LOGIC-PARK-018` | **Standalone Multi-Level Parking Complexes (`Rule 14`)** | Front setback = Table-III Building Line; Remaining sides = **`50%` of Table-III setbacks**; **`100%` Building Permit & Impact Fee Exemption** + 5-yr Property Tax moratorium + **100% equivalent BUA awarded as TDR**! | `Rule 14(a)-(f)`, `G.O.168` pp. 19–20 |
