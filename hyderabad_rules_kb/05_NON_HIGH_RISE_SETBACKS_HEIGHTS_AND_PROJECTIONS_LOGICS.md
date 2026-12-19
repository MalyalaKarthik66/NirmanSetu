# 05 — Non-High-Rise Buildings (`< 21m`): Setbacks, Heights, 2024 Commercial/Industrial Tables & Projections Logics

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rule 5 (Table-III)** & **Rule 6**, Pages 9–12 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 7, MA&UD` dated `05.01.2016`, Amendments 6 & 7, Page 3 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/3_GOMsNo_7_MA_UD_dt_05012016.pdf))
> - `G.O.Ms.No. 143, MA&UD` dated `24.09.2024`, **`Table-III(A)`** (Light/Service/Extensive Industry), Pages 2–3 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.143_24-09-2024.pdf))
> - `G.O.Ms.No. 144, MA&UD` dated `24.09.2024`, **`Table-III(B)`** (Flatted Factories), Page 2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.144_24-09-2024.pdf))
> - `G.O.Ms.No. 145, MA&UD` dated `24.09.2024`, **`Table-III(C)`** (Commercial Buildings), Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.145-for-reform3.pdf))
> - `G.O.Ms.No. 95, MA&UD` dated `21.03.2026`, Clauses 5(i), 5(ii) & 5(ii)[ix], Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.95-TDR-Utilization-21-03-2026.pdf))

---

## 1. Critical 2024–2026 Table-Selector Logic (`LOGIC-NHR-001`)

> **MAJOR AMENDMENT ALERT:** In 2012, `Table-III` applied uniformly to all Non-High-Rise buildings (`<18m`). As of **December 2026**, there are **FOUR distinct Table-III matrices** AND a **new `18m–21m` Non-High-Rise TDR band**:

1. **Height Boundary (`G.O.Ms.No. 95/2026` Clause 5(i), Page 1):**
   * High-Rise now begins at **`21.0m`** (excluding parapet wall, staircase headroom, lift machine room, water tank per `Rule 2(e)-(f)`).
   * **Stilt Exclusion (`Rule 5(c)`, Page 10):** For Non-High-Rise Table-III lookups, **a Stilt Floor used exclusively for parking is EXCLUDED from the permissible height** in Column 4 of Table-III! *(Except in Banjara/Jubilee Hills Table-I where 15m includes stilt, and note that for `18m to <21m` under `G.O.95/2026` Clause 5(ii): in plots `750–2000 sq.m`, buildings from `18m to 21m` height are permitted **ONLY through utilization of TDR** + required parking!)*
2. **Occupancy-Based Table Router:**
   * `IF occupancy IN ["RESIDENTIAL", "INSTITUTIONAL", "EDUCATIONAL", "HOSPITAL_NH", "ASSEMBLY"]:` -> Use **Master `Table-III`** (`G.O.168/2012` pp. 9–10 + `G.O.7/2016` Amend-6).
   * `IF occupancy IN ["COMMERCIAL", "OFFICE", "HOTEL_NH", "RETAIL", "RESTAURANT", "IT_ITES_NH"]:` -> Use **`Table-III(C)`** (`G.O.Ms.No. 145/2024` pp. 1–2)!
   * `IF occupancy == "STANDALONE_INDUSTRY":` -> Use **`Table-III(A)`** (`G.O.Ms.No. 143/2024` p. 2)!
   * `IF occupancy == "FLATTED_INDUSTRY":` -> Use **`Table-III(B)`** (`G.O.Ms.No. 144/2024` p. 2)!

---

## 2. Master `Table-III`: Residential & Institutional Non-High-Rise (`G.O.168` pp. 9–10 + `G.O.7/2016` Amend-6)

*(Note: Plot Area = **Net Plot Area** after deducting any road-widening surrender per `Rule 5(f)(i)`, Page 10; Height = Building height **excluding Stilt parking floor** per `Rule 5(c)`, Page 10.)*

| Sl. | Net Plot Area (`sq.m`) | Permissible Parking Floors | Max Height Excl. Stilt (`m`) | Min Front Setback (`m`) by Abutting Road Width:<br>`≤12m` \| `>12–18m` \| `>18–24m` \| `>24–30m` \| `>30m` | Min Setback on Remaining 3 Sides (`m`) |
| :-: | :--- | :--- | :---: | :---: | :---: |
| **1** | `< 50` | Stilt floor *(G.O.7/2016)* | `7.0` | `1.5` \| `1.5` \| `3.0` \| `3.0` \| `3.0` | **`0.0` (`-`)** |
| **2a** | `50 – 100` | Stilt floor *(G.O.7/2016)* | `7.0` | `1.5` \| `1.5` \| `3.0` \| `3.0` \| `3.0` | **`0.0` (`-`)** |
| **2b** | `50 – 100` | Stilt floor *(G.O.7/2016)* | `10.0` | `1.5` \| `1.5` \| `3.0` \| `3.0` \| `3.0` | **`0.5`** |
| **3** | `>100 – 200` | Stilt floor *(G.O.7/2016)* | `10.0` | `1.5` \| `1.5` \| `3.0` \| `3.0` \| `3.0` | **`1.0`** |
| **4a** | `>200 – 300` | Stilt floor | `7.0` | `2.0` \| `3.0` \| `3.0` \| `4.0` \| `5.0` | **`1.0`** |
| **4b** | `>200 – 300` | Stilt floor | `10.0` | `2.0` \| `3.0` \| `3.0` \| `5.0` \| `6.0` | **`1.5`** |
| **5a** | `>300 – 400` | Stilt floor | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`1.5`** |
| **5b** | `>300 – 400` | Stilt floor | `12.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`2.0`** |
| **6a** | `>400 – 500` | Stilt floor | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`2.0`** |
| **6b** | `>400 – 500` | Stilt floor | `12.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`2.5`** |
| **7a** | `>500 – 750`* | Stilt floor | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`2.5`** |
| **7b** | `>500 – 750`* | Stilt floor | `12.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`3.0`** |
| **7c** | `>500 – 750`* | Stilt floor | `15.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`3.5`** |
| **8a** | `>750 – 1000` | Stilt + 1 Cellar | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`3.0`** |
| **8b** | `>750 – 1000` | Stilt + 1 Cellar | `12.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`3.5`** |
| **8c** | `>750 – 1000` | Stilt + 1 Cellar | `15.0` *(18–21m ONLY via TDR per G.O.95/2026!)* | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`4.0`** *(6.0m / TDR rules for 18–21m)* |
| **9a** | `>1000 – 1500` | Stilt + 2 Cellars | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`3.5`** |
| **9b** | `>1000 – 1500` | Stilt + 2 Cellars | `12.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`4.0`** |
| **9c** | `>1000 – 1500` | Stilt + 2 Cellars | `15.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`5.0`** |
| **9d** | `>1000 – 1500` | Stilt + 2 Cellars | `18.0`** *(18–21m ONLY via TDR per G.O.95/2026!)* | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`6.0`** |
| **10a** | `>1500 – 2500` | Stilt + 2 Cellars | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`4.0`** |
| **10b** | `>1500 – 2500` | Stilt + 2 Cellars | `15.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`5.0`** |
| **10c** | `>1500 – 2500` | Stilt + 2 Cellars | `18.0`** *(18–21m: TDR required if ≤2000 sq.m; Table-IV 7m if >2000 sq.m)* | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`6.0`** |
| **11a** | `> 2500` | Stilt + ≥2 Cellars | `7.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`5.0`** |
| **11b** | `> 2500` | Stilt + ≥2 Cellars | `15.0` | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`6.0`** |
| **11c** | `> 2500` | Stilt + ≥2 Cellars | `18.0`** *(up to <21m)* | `3.0` \| `4.0` \| `5.0` \| `6.0` \| `7.5` | **`7.0`** |

* **`**Rule 5(e)` Footnote (Page 10):** Buildings of height **`> 15.0m` and `< 18.0m` (now `< 21.0m`)** in Sl.Nos. 9, 10, 11 are permitted **ONLY if the plot abuts a minimum `12.0m` (`40 ft`) wide road**!

---

## 3. Amended `Table-III(C)`: Commercial Buildings (`G.O.Ms.No. 145` dt 24.09.2024, Pages 1–2) & `Table-III(A)/(B)` Industrial (`G.O.143 & 144/2024`)

Look at how significantly **`G.O.Ms.No. 145/2024`** reduced setbacks for **Commercial Buildings** (and `G.O.143/2024` introduced identical values in `Table-III(A)` for Standalone Industries, while `G.O.144/2024` introduced rows 6–8 up to 15m in `Table-III(B)` for Flatted Factories):

| Sl. | Net Plot Area (`sq.m`) | Parking Provision | Max Height Excl. Stilt (`m`) | Min Front Setback (`m`) by Road Width:<br>`≤12m` \| `>12–18m` \| `>18–24m` \| `>24–30m` \| `>30m` | Min Setback on Remaining Sides (`m`) | Comparison vs 2012 Table-III! |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- |
| **1a** | `Up to 300` | Stilt floor | `7.0` | `2.0` \| `2.0` \| `2.0` \| `3.0` \| `4.0` | **`1.0`** | Front reduced from `3–5m` to `2–4m`! |
| **1b** | `Up to 300` | Stilt floor | `10.0` | `2.0` \| `2.0` \| `2.0` \| `4.0` \| `5.0` | **`1.5`** | Front reduced from `3–6m` to `2–5m`! |
| **2a** | `>300 – 400` | Stilt floor | `7.0` | `2.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`1.5`** | Front reduced by `1.0m` across all roads! |
| **2b** | `>300 – 400` | Stilt floor | `12.0` | `2.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`2.0`** | Front reduced by `1.0m`! |
| **3a/b** | `>400 – 500` | Stilt floor | `7.0 / 12.0` | `2.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`2.0`** | Side setback at 12m cut from `2.5m` to `2.0m`! |
| **4a/b/c** | `>500 – 750`* | Stilt *(+1 Cellar conditional per Rule 5(d))* | `7.0 / 12.0 / 15.0` | `2.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`2.0`** | Side setback at 15m cut from **`3.5m` to `2.0m`**!! |
| **5a/b/c** | `>750 – 1000` | Stilt + 1 Cellar | `7.0 / 12.0 / 15.0` | `2.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`2.0`** | Side setback at 15m cut from **`4.0m` to `2.0m`**!! |
| **6a** | `>1000 – 2000` | Stilt + 1 Cellar | `7.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`2.5`** | Side cut from `3.5–4.0m` to `2.5m`! |
| **6b** | `>1000 – 2000` | Stilt + 1 Cellar | `12.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`3.0`** | Side cut from `4.0m` to `3.0m`! |
| **6c/d** | `>1000 – 2000` | Stilt + 1 Cellar | `15.0 / 18.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`4.0`** | Side at 18m cut from **`6.0m` to `4.0m`**!! |
| **7a** | `>2000 – 4000` | Stilt + 2 Cellars | `7.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`4.0`** | Side cut from `5.0m` to `4.0m`! |
| **7b** | `>2000 – 4000` | Stilt + 2 Cellars | `12.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`4.5`** | Explicit 12m tier added! |
| **7c/d** | `>2000 – 4000` | Stilt + 2 Cellars | `15.0 / 18.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`5.0`** | Side at 18m cut from **`7.0m` to `5.0m`**!! |
| **8a** | `Above 4000` | Stilt + ≥2 Cellars | `7.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`4.0`** | Side cut from `5.0m` to `4.0m`! |
| **8b** | `Above 4000` | Stilt + ≥2 Cellars | `15.0` | `3.0` \| `3.0` \| `4.0` \| `5.0` \| `6.5` | **`5.0`** | Side cut from `6.0m` to `5.0m`! |
| **8c** | `Above 4000` | Stilt + ≥2 Cellars | `18.0` | `3.0` \| `7.0` \| `7.0` \| `7.0` \| `7.0` | **`7.0`** | Front on >12m road = `7.0m`, sides = `7.0m`. |

---

## 4. Mandatory Non-High-Rise Sub-Conditions & Projections (`Rule 5(c)–(f)` & `Rule 6`) (`LOGIC-NHR-010` to `026`)

1. **`LOGIC-NHR-010` (Stilt Parking Clear Height — `Rule 5(c)` p. 10 + `G.O.7/2016` Amend-7 p. 3):**
   * `IF has_stilt_floor:`
     * Standard stilt: `stilt_height_m >= 2.5` (and typically capped by stilt norms so it isn't converted into habitable floor; `G.O.7/2016` mandates summary demolition if enclosed/partitioned!).
     * Mechanical two-tier / car-lift parking floor: `parking_floor_height_m >= 4.5` (`FAIL` if `<4.5m`).
2. **`LOGIC-NHR-011` (Multi-Road / Corner Plot Front Setback — `Rule 5(f)(ii)` p. 10):**
   * `IF plot.abutting_roads_count > 1:`
     * For Commercial / Apartments / Non-Individual-Residential: **Front Setback MUST face the wider road**, and remaining road/sides take Column-10 setback.
     * For **Individual Residential Building**: Applicant MAY choose front setback on either road **PROVIDED** no vehicular/gate access is taken from the other road(s)!
3. **`LOGIC-NHR-012` (1m Greenery Strip — `Rule 5(f)(iii)-(iv)` p. 10):**
   * **ALL plots:** `front_greenery_strip_width_m >= 1.0` inside front setback.
   * **Plots `> 300 sq.m`:** In addition, `peripheral_greenery_strip_remaining_sides_m >= 1.0` continuously on remaining 3 sides! (Non-maintenance penalty = `+10%` additional Property Tax every year per `Rule 5(f)(vi)`).
4. **`LOGIC-NHR-013` (5% Organized Open Space / Tot-Lot — `Rule 5(f)(v)` p. 10 + `G.O.143/2024` Amend-4 p. 3):**
   * **Residential / Institutional plots `> 750 sq.m`** AND **Industrial plots `> 2000 sq.m`** *(amended from 750 sq.m to 2000 sq.m for Industrial by `G.O.143/2024` p. 3!)*:
   * Must provide **`>= 5.0%` of total site area** as Organized Open Space (tot-lot/greenery) **OVER AND ABOVE mandatory setbacks**, with `each_pocket_min_width_m >= 3.0` and `each_pocket_min_area_sqm >= 15.0`!
5. **`LOGIC-NHR-014` (`3m × 3m` Public Utility / Transformer Space — `Rule 5(f)(vii)` p. 10):**
   * `IF net_plot_area_sqm >= 750.0:` Must earmark **`3.0m × 3.0m` (`9.0 sq.m`)** within site for distribution transformer / public utilities!
6. **`LOGIC-NHR-015` (Transfer of Setback Rules — `Rule 5(f)(viii)-(ix)` p. 10):**
   * **NEVER allowed from Front Setback!** (`front_setback_transfer_m > 0 -> FAIL`).
   * **Plots `300 – 750 sq.m`:** Up to **`1.0m`** side/rear setback transfer allowed from one side to another without exceeding overall permissible plinth area.
   * **Plots `> 750 sq.m`:** Up to **`2.0m`** side/rear setback transfer allowed, **SUBJECT TO maintaining `>= 2.5m` minimum setback** on the reduced side and without exceeding permissible plinth area! *(Also note `Rule 13(c)(xii)` p. 19: if setback transfer is used, visitors' parking is NOT allowed in mandatory setbacks!)*
7. **`LOGIC-NHR-016` (Narrow Plot Ribbon Compensation — `Rule 5(f)(x)` pp. 10–11):**
   * `IF plot_area_sqm <= 400.0 AND plot_length_m >= 4.0 * plot_width_m AND plot.is_made_up_subdivided_plot == False:`
   * Side setbacks may be compensated in front & rear setbacks keeping aggregate setback area constant, subject to `min_side_setback_m >= 1.0` (if `height_m <= 10.0`) or `>= 2.0` (if `10.0 < height_m <= 15.0`).
8. **`LOGIC-NHR-017` (TDR-Based Setback Relaxation in Non-High-Rise — `G.O.Ms.No. 95/2026` Rule 17(d)(ix), Page 2):**
   * Effective `21.03.2026`, Non-High-Rise buildings may avail setback relaxation by loading equivalent **TDR**, subject to maintaining **minimum road-widening floor setbacks** (`Rule 16(b)`: Front building line `≥6m` on `≥30m` road, `≥3m` on `18–30m` road, `≥2m` on `<18m` road; Side/Rear `≥2.0m` up to `12m` ht, `≥2.5m` for `12–15m` ht, `≥3.0m` for `15–18m` ht)!
9. **`LOGIC-NHR-018` (Inner Courtyard / Ventilation Shaft — `Rule 5(f)(xi)` p. 11):**
   * If rooms derive light/ventilation from an inner chowk/duct: `open_to_sky == True AND area_sqm >= 9.0 AND min_side_m >= 2.0` (allowed above stilt floor).
10. **`LOGIC-NHR-019` (Distance Between Two Blocks — `Rule 5(f)(xii)` p. 11):**
    * `distance_between_blocks_m >= side_setback_of_taller_block_table_III` (and **cannot** be counted as 5% tot-lot!).
11. **`LOGIC-NHR-020` (Mandatory Technical Submissions Above `10m` Height — `Rule 5(f)(xviii)` pp. 11–12):**
    * `IF proposal.height_m > 10.0:` Must include: (a) Empanelled Geotechnical / Soil Test Report, (b) Certified Structural Designs & Drawings considering SBC, (c) Signatures of Owner + Builder + Architect + Structural Engineer, (d) Registered Development Agreement (if builder), (e) ₹100 Stamp Paper Undertaking not to hand over possession before OC, and (f) **All Risks Insurance Policy** for construction period! *(Plus for Heavy Industries of ANY height: **OU / JNTU Structural Proof-Check Certificate** is mandatory per `G.O.144/2024` p. 2!)*
12. **`LOGIC-NHR-021` (Projections & Accessory Structures in Mandatory Setbacks — `Rule 6` p. 12 + `G.O.143/2024` p. 3):**
    * **Cornice / Chajja / Weather Shade:** Max width = **`0.60 m` (`60 cm`)**. Any chajja `> 0.60m` = **`FAIL`**.
    * **Balconies & Corridors in Non-High-Rise (`Rule 6(b)`):** **ZERO (`0.0 m`) projection permitted into mandatory setbacks!** Setbacks MUST be measured clear from the outer edge of any balcony/corridor! *(Only an un-accessed ground-level portico/canopy may be considered in front open space).*
    * **Individual Residential Plots `> 300 sq.m` Accessory Structures (`Rule 6(c)`):** Front setback allows ONLY a `≤ 2.0 sq.m` security guard booth; rear/side setbacks allow septic tank, well, parking shed, generator room provided `distance_from_boundary_m >= 1.0`, `height_m <= 2.5`, and `width <= 0.25 * plot_width_m`.
    * **Industrial Plots Guard Room / Meter Room / Watch Tower (`G.O.143/2024` Rule 5(f)(xix), Page 3):** Watchman shelter max height `4.0m`, watch tower max height `15.0m`; max combined area = `10 sq.m` (`≤450 sq.m` plot), `20 sq.m` (`450–2000 sq.m`), `45 sq.m` (`2000 sq.m–4 Ha`), `60 sq.m` (`4–20 Ha`), `+10 sq.m` per extra `20 Ha`; Rest rooms `≤ 2%` covered area; IT Park plot allows `≤ 10%` BUA employee housing + `≤ 5%` BUA commercial/cafeteria!
