# 06 — High-Rise Buildings (`≥ 21m`), Podium Parking, Multiplexes & Special Typologies Logics

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rules 7, 8, 9, 10, 11, 12**, Pages 12–17 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 7, MA&UD` dated `05.01.2016`, Amendments 8–14, Pages 3–4 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/3_GOMsNo_7_MA_UD_dt_05012016.pdf))
> - `G.O.Ms.No. 50, MA&UD` dated `22.04.2019`, Amendment-6 (**Substituted Table-IV up to >120m**), Page 2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/4_GOMsNo_50_MA_UD_dt_22042019.pdf))
> - `G.O.Ms.No. 65, MA&UD` dated `31.05.2019`, Page 1 (**Deletes >40m length footnote**) ([Official JPEG](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/5_GOMsNo_65_MA_UD_dt_31052019.jpg))
> - `G.O.Ms.No. 103, MA&UD` dated `03.07.2021`, Pages 1–2 (**Podium Parking Rules**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO-103-dt_03-07-2021-podium-parking.pdf)) & `Memo No. 15579/Plg.III/2022` dated `22.12.2022` (**Supersedes Memo 5544/2022**) ([Official JPEG](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/Memo-No.15579Plg1112022%2Cdt-22.12.2022.jpeg))
> - `G.O.Ms.No. 95, MA&UD` dated `21.03.2026`, Clauses 5(i)–(vi), Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.95-TDR-Utilization-21-03-2026.pdf))
> - `G.O.Ms.No. 486/2007` (`Annexure-III`, pp. 282–287) + `G.O.Ms.No. 342/2013` + `G.O.Ms.No. 8/2016` (**Multiplex Rules**)

---

## 1. High-Rise Definition, Minimum Plot Size & 2026 Eligibility Logics (`LOGIC-HR-001` to `004`)

1. **`LOGIC-HR-001` (2026 High-Rise Height Definition — `G.O.Ms.No. 95` dt 21.03.2026, Clause 5(i), Page 1):**
   * Substituted `Rule 2(f)`: **`High-Rise Building` means a building with `21.0 meters or more` in height** *(chimneys, cooling towers, boiler rooms, lift machine rooms, cold storage & non-working industrial areas, and water tanks & architectural features in other buildings are excluded; parapet wall & staircase headroom also excluded per `Rule 2(e)`).*
   * **Above-Ground Parking Floor Height Exclusion (`G.O.Ms.No. 7/2016` Amendment-9, `Rule 7(a)(xvi)`, Page 3 & `G.O.103/2021` `Rule 7(b)(iv)`, Page 1):**
     * *"Where parking floors (or Podium up to 15m) are provided above ground floor, **the height of the parking floors shall be EXCLUDED while reckoning the height of the building for the purpose of deciding the setbacks as per Table-IV**."*
     * `effective_height_for_table_iv_m = total_building_height_m - above_ground_parking_or_podium_height_m` *(Note: Total physical height above ground still governs AAI Aviation & Fire Services life-safety norms!)*

2. **`LOGIC-HR-002` (Minimum Plot Size & 10% Road-Widening Tolerance — `Rule 7(a)(ii)-(iii)` p. 12 + `G.O.95/2026` p. 1):**
   * Standard High-Rise (`height >= 21.0m`): **`min_gross_or_net_plot_area_sqm >= 2000.0`**.
   * **Road-Widening Shortfall Exception (`Rule 7(a)(iii)`, Page 12):** If gross plot was `>= 2000.0 sq.m` (or affected by road widening) and net plot after road widening has up to **`10%` shortfall** (`1800.0 <= net_plot_area_sqm < 2000.0`), High-Rise **IS PERMITTED** with full proposed height and corresponding Table-IV setbacks!
   * **750–2000 sq.m Mid-Rise `18m–21m` Band (`G.O.Ms.No. 95/2026` Rule 17(d)(viii), Page 1):**
     * `IF 750.0 <= net_plot_area_sqm < 2000.0 AND 18.0 < height_m <= 21.0:` -> Permitted **ONLY if applicant utilizes TDR** for the `18m–21m` increment + satisfies full parking & road width (`≥12m`)! If `uses_tdr == False` -> **`FAIL`**.
   * `IF net_plot_area_sqm < 1800.0 AND height_m > 21.0:` -> **`HARD_FAIL` ("Minimum plot size for High-Rise Buildings (>=21m) is 2000 sq.m (or 1800 sq.m net after road-widening 10% tolerance under Rule 7(a)(iii)).")**

3. **`LOGIC-HR-003` (Prohibited Location Check — `Rule 7(a)(i)` p. 12):**
   * `IF plot.in_annexure_I_or_II_prohibited_highrise_zone AND NOT (plot.in_erstwhile_mch AND plot.road_width_m >= 30.0):` -> **`HARD_FAIL`**.

---

## 2. Latest Valid `Table-IV` for High-Rise Setbacks & Road Widths (`G.O.Ms.No. 50/2019` p. 2 as modified by `G.O.Ms.No. 65/2019` & `G.O.Ms.No. 95/2026`) (`LOGIC-HR-010` to `020`)

| Effective Building Height for Table-IV (`m`) | Min Existing Abutting Road Width (`m`) | Min Side & Rear All-Round Setback (`Col. 4`, `m`) | Min Front Open Space (`Rule 7(a)(xi)` p. 14) | Max 10% TDR Setback Relaxation Floor (`G.O.95/2026` Rule 17(d)(x) p. 2) |
| :--- | :---: | :---: | :--- | :---: |
| `Up to 21 m` | **`12.0 m`** (`40 ft`) | **`7.0 m`** | `max(7.0, Table_III_Building_Line)` *(i.e. `7.5m` if road `>30m`!)* | **`7.0 m`** *(7m absolute floor!)* |
| `Above 21 m – Up to 24 m` | **`12.0 m`** (`40 ft`) | **`8.0 m`** | `max(8.0, Table_III_Building_Line)` | **`7.2 m`** *(8.0 − 10% = 7.2m ≥ 7m)* |
| `Above 24 m – Up to 27 m` | **`18.0 m`** (`60 ft`) | **`9.0 m`** | `9.0 m` | **`8.1 m`** *(9.0 − 10%)* |
| `Above 27 m – Up to 30 m` | **`18.0 m`** (`60 ft`) | **`10.0 m`** | `10.0 m` | **`9.0 m`** *(10.0 − 10%)* |
| `Above 30 m – Up to 35 m` | **`24.0 m`** (`80 ft`) | **`11.0 m`** | `11.0 m` | **`9.9 m`** *(11.0 − 10%)* |
| `Above 35 m – Up to 40 m` | **`24.0 m`** (`80 ft`) | **`12.0 m`** | `12.0 m` | **`10.8 m`** *(12.0 − 10%)* |
| `Above 40 m – Up to 45 m` | **`24.0 m`** (`80 ft`) | **`13.0 m`** | `13.0 m` | **`11.7 m`** *(13.0 − 10%)* |
| `Above 45 m – Up to 50 m` | **`30.0 m`** (`100 ft`) | **`14.0 m`** | `14.0 m` *(+7m service road!)* | **`12.6 m`** *(14.0 − 10%)* |
| `Above 50 m – Up to 55 m` | **`30.0 m`** (`100 ft`) | **`16.0 m`** | `16.0 m` *(+7m service road!)* | **`14.4 m`** *(16.0 − 10%)* |
| `Above 55 m – Up to 70 m` | **`30.0 m`** (`100 ft`) | **`17.0 m`** | `17.0 m` *(+7m service road!)* | **`15.3 m`** *(17.0 − 10%)* |
| `Above 70 m – Up to 120 m` | **`30.0 m`** (`100 ft`) | **`18.0 m`** | `18.0 m` *(+7m service road!)* | **`16.2 m`** *(18.0 − 10%)* |
| `Above 120 m` *(Skyscrapers!)* | **`30.0 m`** (`100 ft`) | **`20.0 m`** | `20.0 m` *(+7m service road!)* | **`18.0 m`** *(20.0 − 10%)* |

> **Look at the `55m+` Amendment Difference!** Under original 2012 `G.O.168` Table-IV (p. 13), `>55m` required `+0.5m` for every `5m` of height without cap (so a `150m` tower in Kokapet/Financial District would have needed `16 + (95/5)*0.5 = 25.5m` all-round setback!). **`G.O.Ms.No. 50/2019` Page 2** capped `70–120m` at **`18.0m`** and `Above 120m` at **`20.0m`**! And **`G.O.Ms.No. 65/2019`** deleted the `+10%` length>40m penalty footnote!

### Essential High-Rise Sub-Conditions (`LOGIC-HR-011` to `019`)
* **`LOGIC-HR-011` (Dead-Wall 1m Reduction Note — `G.O.50/2019` Page 2 Note 1):** Where rooms on a face do NOT derive light & ventilation from that exterior open space, Col. 4 width may be reduced by `1.0m` (subject to `min 3.0m, max 8.0m` — note Fire NOC still enforces minimum `7.0m` fire driveway!).
* **`LOGIC-HR-012` (10% Organized Open Space / Tot-Lot — `Rule 7(a)(vii)`, Page 13):**
  * `tot_lot_open_to_sky_at_ground_sqm >= 0.10 * total_site_area_sqm` **OVER AND ABOVE mandatory setbacks**, with `min_width_m >= 3.0` and `min_pocket_area_sqm >= 50.0`! *(Exception: when Podium is provided, Tot-Lot is allowed ON PODIUM per `G.O.103/2021` `Rule 7(b)(ix)` p. 2!)*
* **`LOGIC-HR-013` (2m Peripheral Green Planting Strip — `Rule 7(a)(viii)` as amended by `G.O.7/2016` Amend-8, Page 3):**
  * `IF setback_m >= 9.0:` Must develop and maintain a **`2.0m` wide soft green planting strip** along the periphery on all sides within setbacks! *(Note: in 2012 it applied to all high-rises including 7m/8m setbacks; `G.O.7/2016` restricted the 2m green strip requirement to setbacks `>= 9.0m` so 7m fire driveways stay unobstructed!)*
* **`LOGIC-HR-014` (7m Black-Topped 2-Lane Service Road on `≥30m` Roads — `Rule 7(a)(ix)`, Page 13):**
  * `IF abutting_road_width_m >= 30.0:` Builder MUST provide a **`7.0m` wide 2-lane black-topped service road** within defined RoW (or deposit full laying cost with Sanctioning Authority).
* **`LOGIC-HR-015` (Spacing Between Two High-Rise Blocks — `Rule 7(a)(xii)`, Page 14):**
  * `space_between_blocks_m >= Table_IV_Col_4_setback` (and cannot be counted toward 10% tot-lot!).
* **`LOGIC-HR-016` (Setback Transfer up to 30m Height — `Rule 7(a)(xiii)`, Page 14):**
  * Permitted ONLY if `height_m <= 30.0`: up to **`2.0m`** uniform transfer from one side to another, **PROVIDED `min_setback_all_sides_m >= 7.0`** and allowable plinth area is not exceeded. (`height_m > 30.0` -> Setback transfer NOT allowed, though `10%` TDR relaxation under `G.O.95/2026` is allowed!).
* **`LOGIC-HR-017` (2m Balcony Projection Above 6m Height — `Rule 7(a)(xiv)`, Page 14):**
  * Unlike Non-High-Rise (where balcony projection = `0m`), in High-Rise buildings **balcony projection up to `2.0m` IS ALLOWED** into open spaces **from `6.0m` height upwards**! (`balcony_projection_m > 2.0` OR `balcony_below_6m_height_m > 0` -> `FAIL`).
* **`LOGIC-HR-018` (High-Rise Inner Courtyard / Chowk — `Rule 7(a)(xv)`, Page 14):**
  * `open_to_sky == True AND courtyard_area_sqm >= 25.0 AND min_side_m >= 3.0`.

---

## 3. Podium Parking + Tower Rules (`G.O.Ms.No. 103/2021` + `Memo 15579/2022`) (`LOGIC-POD-001` to `012`)

`G.O.Ms.No. 103` (03.07.2021) completely replaced `Rule 7(b)` (removing the old 2012 `50m` height cap on podium buildings!), and `Memo No. 15579/Plg.III/2022` (22.12.2022) superseded `Memo 5544/2022`:

| Check ID | Podium / Tower Parameter | Deterministic Rule Condition (`PASS` / `FAIL`) | Clause Citation |
| :--- | :--- | :--- | :--- |
| `LOGIC-POD-001` | **Podium Height Cap** | `podium_height_m <= 15.0` (exempted from overall building height & Tower setbacks!). | `Rule 7(b)(i), (iv)`, `G.O.103` p. 1 |
| `LOGIC-POD-002` | **Site > 10 Acres Multi-Podium Rule** | `IF site_area_acres > 10.0 THEN number_of_podiums >= 2 ELSE FAIL("Single continuous podium prohibited on sites > 10 Acres.")` | `Rule 7(b)(iii)`, `G.O.103` p. 1 |
| `LOGIC-POD-003` | **Podium All-Round Setbacks & Turning Radius** | • If `tower_height_m <= 55.0`: `podium_setback_m >= 7.0` AND `fire_turning_radius_m >= 12.0`.<br>• If `tower_height_m > 55.0`: `podium_setback_m >= 9.0` AND `fire_turning_radius_m >= 14.0`.<br>• Fire driveway between two Podium Blocks: `>= 7.0m` (`≤55m`) or `>= 9.0m` (`>55m`). Turning radius allowed in 2m peripheral green strip. **ZERO setback relaxation allowed at Podium level even in road-widening cases (`Memo 15579/2022` Item 3)!** | `Rule 7(b)(v)`, `G.O.103` p. 1; `Memo 15579` |
| `LOGIC-POD-004` | **Tower Setback & Step-Back (`Memo 15579/2022` Override!)** | Tower setback (measured from plot boundary, inclusive of podium setback) must satisfy `Table-IV` (`Rule 7(b)(vi)`), AND minimum step-back / setback at Tower level from podium edge = **`>= 3.0 m`** (for 2m balcony above 6m, +2 TDR floors, or road-widening relaxation — **superseding `7.0m` of `Memo 5544/2022`!**) + prior Fire NOC mandatory! | `Rule 7(b)(vi)` + `Memo 15579/2022` Items 1–3 |
| `LOGIC-POD-005` | **Basement Count Cap with Podium!** | When Podium floors are provided:<br>• **Commercial Building:** `num_basements <= 3`<br>• **Residential Building:** `num_basements <= 2` *(Except natural cellars arising from sloping terrain per `7(b)(xv)`)*<br>• `basement_setback_m == podium_setback_m` (`7m` or `9m`). | `Rule 7(b)(vii), (viii), (xv)`, `G.O.103` p. 2 |
| `LOGIC-POD-006` | **Fire Tender Perimeter Access** | • Floor area `< 10,000 sq.m` -> Fire tender access to **`>= 1/3` (`33.3%`)** of building perimeter.<br>• Floor area `>= 10,000 sq.m` -> Fire engine access to **`>= 1/2` (`50.0%`)** of building perimeter! | `Rule 7(b)(x)-(xi)`, `G.O.103` p. 2 |
| `LOGIC-POD-007` | **Podium Non-Parking Area Caps** | Podium exclusively for parking EXCEPT: Transitional spaces (visitor lobby, driver waiting, toilets) `<= 2.0%` of floor area, and Building Services `<= 10.0%` of floor area! *(Post-OC misuse -> **confiscation & registration of violated portion in name of ULB/Govt** per `7(b)(xvi)`!)* | `Rule 7(b)(xii), (xvi)`, `G.O.103` p. 2 |
| `LOGIC-POD-008` | **No Front Compound Wall & Facade Match** | **NO compound wall allowed between Podium and Road Right-of-Way (`7(b)(xiii)`)**; Podium facade elevation must match Tower Block (`7(b)(xiv)`). | `Rule 7(b)(xiii)-(xiv)`, `G.O.103` p. 2 |

---

## 4. Multiplexes, Stepped Towers, Group Development, Row/Cluster Housing & Courtyard Commercial (`LOGIC-SPC-001` to `007`)

1. **`LOGIC-SPC-001` (Multiplex Complexes — `G.O.486/2007` pp. 282–286 + `G.O.342/2013` + `G.O.8/2016`):**
   * Definition: Shopping/entertainment complex with **`>= 3` cinema screens**. **Hotels / Service Apartments / Habitable areas are PROHIBITED in the same block as Multiplex screens** — must be a separate block (`Rule 3(a)`, p. 282)!
   * Minimum Site & Road: `plot_area_sqm >= 3000.0`, `existing_bt_road_width_m >= 18.0` (`24m` if block `30–45m` ht; `30m` + `7m` service road if `>45m` ht). Prohibited in `Annexure-I/II` congested/no-high-rise areas, purely residential localities, and major road junctions!
   * Mandatory Pre-Requisites: **Traffic Impact Study + Commissioner of Police (Traffic) NOC + DG Fire Services Provisional NOC + AAI NOC (if applicable)**.
   * Multiplex Setbacks (`Rule 7.3(A)`, p. 283): Front = `12m` (up to `40m` ht), `13m` (`40–45m`), `14m` (`45–50m`), `15m` (`>50m`); Remaining sides = `6m` (`≤15m` ht), `7m` (`15–21m`), `8m` (`21–24m`), `9m` (`24–27m`), `10m` (`27–30m`), `11m` (`30–34m`), `12m` (`35–40m`), `13m` (`40–45m`), `14m` (`45–50m`), `16m` (`>50m`).
   * **Two Key Multiplex Amendments:**
     * *Screen Block Height (`G.O.Ms.No. 8/2016` p. 2):* Removed old `30m` hard cap on multiplex screen block; now allowed above `30m` **subject to Fire Services + AAI NOC**!
     * *Road-Widening Concession (`G.O.Ms.No. 342/2013` p. 3):* If land surrendered free for road widening, applicant gets `Rule 17` TDR OR up to **`2.0m` setback relaxation on remaining 3 sides (NEVER front!) ONLY on upper floors above Ground + First Floor** (keeping full setback at G+1 and `>= 7.0m` clear above G+1)!
   * Greenery & Parking: `60%` BUA parking (in Corporations), `10%` tot-lot + `2m` green strip + **`1 tree per 100 sq.m` of site area** (`Rule 7.8(iv)` p. 286).

2. **`LOGIC-SPC-002` (Stepped / Pyramidal High-Rise `>30m` — `Rule 7(c)` p. 14):**
   * Ground level (first 5 floors): `all_round_setback_m >= 9.0`; Upper floors: `+1.0m` all-round step-back for every `5` upper floors or `15m` height!

3. **`LOGIC-SPC-003` (Group Development Schemes — `Rule 8` pp. 14–16 + `G.O.7/2016` Amends 10–11 + `G.O.33/2013` p. 24):**
   * `site_area_sqm >= 4000.0`, `existing_bt_road_m >= 12.0`, `organized_open_space >= 10%` (`min 3m width, 50 sq.m pocket`, gifted free to ULB before OC for resident association maintenance per `G.O.7/2016` Amend-11!), **`12.0m` 2-lane peripheral public through-road** on one side if no existing abutting peripheral road (eligible for Road-Widening TDR/concessions per `G.O.7/2016` Amend-10!), internal main roads `9–18m`, loop roads `9m`, cul-de-sacs `8m` (`50–100m` length, `9m` turning radius), `6m` pathway for blocks `≤12m`. *(Plus outside GHMC in HMDA: `3%` land or `1.5×` basic value to HMDA per `G.O.33/2013` p. 24).*

4. **`LOGIC-SPC-004` (Row Housing / Row Shopping — `Rule 9` p. 16):**
   * `site_area_sqm >= 1000.0`, plot size `50–125 sq.m`, max `8` plots per row, `>= 6.0m` block separation, internal staircase only, `>= 9.0m` internal road (`6m` cul-de-sac `≤50m` long), `10%` open space (`+5%` amenities if `>5 acres`), height `≤7m (G+1)` for `≤100 sq.m` plot and `≤10m (G+2)` for `>100–125 sq.m`, Front `3.0m`, Rear `1.5m` (interchangeable).

5. **`LOGIC-SPC-005` (Cluster Housing — `Rule 10` p. 16):**
   * `site_area_sqm >= 1000.0`, min plot `25 sq.m`, max `20` houses/cluster, cluster central open space `>= 36 sq.m` (`min width 6m`), max height `6.0m (2 floors)`, access road `>= 9.0m`, pedestrian path / inter-cluster gap `>= 6.0m`.

6. **`LOGIC-SPC-006` ('U'-Type Central Courtyard Commercial — `Rule 12` p. 17 + `G.O.7/2016` Amend-13 p. 4):**
   * Min plot reduced from `2000 sq.m` to **`1000.0 sq.m`** (`G.O.7/2016` p. 4)! Front setback per Table-III/IV; side & rear reduced to `2.0m` (`≤15m` ht), `3.0m` (`15–18m` ht), `7.0m` (`High-Rise ≤30m` / Fire Act) with saved area transferred to central courtyard (`courtyard_depth >= 0.50 * avg_building_depth AND courtyard_width_m >= 10.0`).
