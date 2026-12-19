# 08 — Transferable Development Rights (TDR), Road Widening & Water-Body Surrender Logics (Updated to G.O.Ms.No. 95 of March 2026)

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rule 16 & Rule 17**, Pages 22–24 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 7, MA&UD` dated `05.01.2016`, Amendments 16 & 17, Pages 5–6 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/3_GOMsNo_7_MA_UD_dt_05012016.pdf))
> - `G.O.Ms.No. 330, MA&UD` dated `28.12.2017`, Page 1 ([Official JPEG](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/7_GOMsNo_330_MA_UD_dt_28122017.jpg))
> - `G.O.Ms.No. 50, MA&UD` dated `22.04.2019`, Amendment-7, Page 2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/4_GOMsNo_50_MA_UD_dt_22042019.pdf))
> - `G.O.Ms.No. 235, MA&UD` dated `12.12.2022`, Page 1 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.NO.235-MA-%26-UD-dt-12.12.2022.pdf))
> - `G.O.Ms.No. 16, MA&UD` dated `16.01.2026`, Pages 1–3 (**CURE FTL/MFL/Buffer TDR**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.16_TDR_policy_16-01-2026.pdf))
> - `G.O.Ms.No. 95, MA&UD` dated `21.03.2026`, Pages 1–2 (**Latest TDR Utilization & Mandatory High-Rise Loading Slabs**) ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.95-TDR-Utilization-21-03-2026.pdf))

---

## 1. Mandatory Road-Widening Surrender & Concession Options (`Rule 16`) (`LOGIC-TDR-001` to `005`)

1. **`LOGIC-TDR-001` (Mandatory Free Gift Deed Before Sanction — `Rule 16(a)` p. 22):**
   * `IF plot.affected_by_masterplan_or_rdp_road_widening_area_sqm > 0:`
   * Applicant **MUST** surrender `affected_area_sqm` free of cost via **Registered Gift Deed** to the Sanctioning Authority (`net_plot_area_sqm = gross_plot_area_sqm - affected_area_sqm`). If `will_surrender_free == False` -> **`HARD_FAIL` ("No development permission shall be given unless road-widening affected area is surrendered free of cost under Rule 16(a).")**

2. **`LOGIC-TDR-002` (Six Statutory Concessions for Road-Widening Land Losers — `Rule 16(b)` as substituted by `G.O.7/2016` Amend-16, Page 5):**
   Upon surrendering affected land free of cost, the owner may opt for **any ONE or COMBINATION** of:
   * **Option A:** Take a **400% TDR Certificate** (`G.O.330/2017` substituting `200%` of 2012 and `250%` of `G.O.7/2016`!).
   * **Option B:** Construct **additional floor(s)** on remaining plot with BUA equivalent to surrendered area (subject to Fire & AAI safety).
   * **Option C:** Avail **Setback Concessions** on remaining plot, **STRICTLY SUBJECT TO MINIMUM SAFETY FLOORS**:
     * **Non-High-Rise Minimum Front Building Line Floor:**
       * Road `>= 30.0m`: `front_setback_m >= 6.0`
       * Road `>= 18.0m` and `< 30.0m`: `front_setback_m >= 3.0`
       * Road `< 18.0m`: `front_setback_m >= 2.0`
     * **Non-High-Rise Minimum Side & Rear Setback Floor:**
       * Height `<= 12.0m`: `side_and_rear_setback_m >= 2.0`
       * Height `> 12.0m` and `<= 15.0m`: `side_and_rear_setback_m >= 2.5`
       * Height `> 15.0m` and `<= 18.0m` (`<21m`): `side_and_rear_setback_m >= 3.0`
     * **High-Rise Minimum Clear All-Round Setback Floor:**
       * **`all_round_clear_setback_m >= 7.0`** on ALL sides without obstructions (except soft 2m green strip where setback `≥9m`) for fire-tender movement! *(And if Podium exists, **ZERO relaxation at Podium level**; Tower level min `3.0m` per `Memo 15579/2022`!)*
   * **Option D:** Adjust surrendered land basic SRO value against **Building Permit Fee & Charges** *(ONLY where road widening is physically in progress)*.
   * **Option E:** Adjust surrendered land basic SRO value against **City Level Infrastructure Impact Fee** *(for formation of new Master Plan roads / link roads)*.

3. **`LOGIC-TDR-003` (Post-Concession Total Built-Up Area Cap — `Rule 16(c)` p. 22 + `G.O.50/2019` Amend-7 p. 2):**
   * `proposed_bua_after_concession <= bua_permissible_on_gross_plot_before_widening + bua_equivalent_of_surrendered_area` (irrespective of floor-to-floor height or building shape before/after widening).

4. **`LOGIC-TDR-004` (Modified / Deleted Master Plan Road Option — `G.O.Ms.No. 95/2026` Rule 17(d)(xi), Page 2):**
   * Where a Master Plan road affecting a plot is modified, reduced, or deleted, applicant may EITHER (a) pay applicable development/conversion charges in cash, OR (b) **submit equivalent value of TDR** in lieu of charges!

---

## 2. TDR Grant Quantum Multipliers (`G.O.330/2017` + `G.O.16/2026` Rule 17(f)) (`LOGIC-TDR-010`)

| Surrendered Land Category | 2012 Rate (`G.O.168`) | 2016 Rate (`G.O.7`) | **2026 Valid TDR Grant Multiplier** | Legal Authority |
| :--- | :---: | :---: | :---: | :--- |
| **Master Plan Road / RDP Widening / Group Dev 12m Peripheral Road** | `200%` | `250%` | **`400%` of surrendered area** | `G.O.Ms.No.330` dt 28-12-2017 (`Rule 17(b)(i)`) |
| **Private Land Nala Widening (even if not in revenue records)** | `100%` | `100%` | **`400%` of surrendered area** *(on par with road widening)* | `G.O.Ms.No.16` dt 16-01-2026 (`Rule 17(f)(v)`, p. 2) |
| **Land Outside Buffer Required for Public Water-Body Conservation** | — | — | **`400%` of surrendered area** | `G.O.Ms.No.16` dt 16-01-2026 (`Rule 17(f)(iv)`, p. 2) |
| **Land Falling in Lake / River Buffer Zone (CURE notified projects)** | `100%` | `100%` | **`300%` of surrendered area** | `G.O.Ms.No.16` dt 16-01-2026 (`Rule 17(f)(iii)`, p. 2) |
| **Land Falling Inside Lake FTL or River MFL (CURE notified projects)** | `100%` | `100%` | **`200%` of surrendered area** | `G.O.Ms.No.16` dt 16-01-2026 (`Rule 17(f)(ii)`, p. 2) |
| **Heritage Building / Precinct Adaptive Reuse OR Standalone Parking Complex** | `100%` | `100%` | **`100%` of site / BUA** | `G.O.Ms.No.168` `Rule 17(b)(ii)` p. 23 & `Rule 14(a)` p. 19 |

* **Special Governance Guardrails on Water-Body TDR (`G.O.Ms.No. 16/2026` Clauses vii–xi, Pages 2–3):**
  * Applies ONLY to Lake Development & Riverfront projects notified by Government and taken up by HMDA / GHMC / HYDRAA / MRDCL / ULBs / TGIIC (`Clause viii`).
  * Requires joint clearance from **Executive Engineer (Irrigation)** + **Additional Collector (Revenue)** (`Clause ix`), and **prior Government approval if bulk land > 1.0 Acre** (`Clause xi`).

---

## 3. TDR Utilization, Additional Floors, Setback Relaxation & **Mandatory High-Rise TDR Loading** (`G.O.Ms.No. 95` dt 21.03.2026) (`LOGIC-TDR-020` to `026`)

> **CRITICAL MARCH 2026 AMENDMENT:** Any rule engine using `G.O.168/2012` (1 extra floor), `G.O.330/2017` (2 extra floors), or `G.O.16/2026` (10% mandatory TDR above 10th floor) is **OUTDATED as of 21 March 2026**! Here is the exact active deterministic logic from **`G.O.Ms.No. 95` (21.03.2026)**:

### A. Relative Land Value Formula & Geographic Scope (`Rule 17(c)` + `G.O.235/2022`) (`LOGIC-TDR-020`)
* **Geographic Scope:** TDR Certificates issued anywhere within **HMDA Area** can be utilized across the entire **HMDA Area** (`G.O.Ms.No. 235/2022` Amendment-1 p. 1, replacing `"ORR limits"` of `G.O.264/2019`). Unauthorized buildings CANNOT use TDR except under Sec 455A HMC Act regularization (`33%` compounding equivalent TDR per `G.O.235/2022`) or Rule 26(d) ≤10% non-high-rise setback compounding.
* **Value Adjustment Formula:**
  $$\text{Usable Built-Up Area at Import Site (sq.m)} = \text{TDR Certificate Area (sq.m)} \times \frac{\text{SRO Basic Land Value at Export (Origin) Site}}{\text{SRO Basic Land Value at Import (Receiving) Site}}$$

### B. Optional TDR Benefits: Mid-Rise Unlock, Extra Floors & Setback Relaxation (`LOGIC-TDR-021` to `023`)

1. **`LOGIC-TDR-021` (`750–2000 sq.m` Plots Building `18m–21m` Height — `Rule 17(d)(viii)`, `G.O.95/2026` p. 1):**
   * `IF 750.0 <= net_plot_area_sqm <= 2000.0 AND 18.0 < proposed_height_m <= 21.0:`
   * **MANDATORY TDR CONDITION:** Permitted **ONLY** if the built-up area between `18m` and `21m` height is backed by **TDR utilization**, plus full Table-V parking and `≥12m` road width!
2. **`LOGIC-TDR-022` (Maximum Additional Floors via TDR on Plots `> 2000 sq.m` — `Rule 17(d)(xii)`, `G.O.95/2026` p. 2):**
   * Replaces the old flat "2 additional floors" cap for plots `> 2000.0 sq.m` (subject to Fire NOC & AAI NOC):
     * Abutting **`40 ft` (`12.0m`) to `< 60 ft` (`18.0m`) road** -> Up to **`+3 additional floors`** via TDR!
     * Abutting **`60 ft` (`18.0m`) to `< 80 ft` (`24.0m`) road** -> Up to **`+4 additional floors`** via TDR!
     * Abutting **`80 ft` (`24.0m`) and above road** -> Up to **`+5 additional floors`** via TDR!
   * *(For plots `<= 2000.0 sq.m`, earlier `G.O.330/2017` up to `+2` floors / `18–21m` cap applies).*
3. **`LOGIC-TDR-023` (Setback Relaxation via Purchased TDR — `Rule 17(d)(ix)–(x)`, `G.O.95/2026` p. 2):**
   * **Non-High-Rise (`<21m`):** Setback relaxation allowed via TDR down to the `Rule 16(b)` road-widening safety floors (`6m/3m/2m` front; `2.0m/2.5m/3.0m` sides & rear).
   * **High-Rise (`≥21m`):** Up to **`10%` relaxation of permissible Table-IV setbacks** allowed via TDR, **SUBJECT TO `min_all_round_setback_m >= 7.0`**!

### C. MANDATORY High-Rise TDR Loading Above 10th Floor! (`Rule 17(f)(xii)` as substituted by `G.O.Ms.No. 95/2026` Clause 5(vi), Page 2) (`LOGIC-TDR-025`)

> **EVERY HIGH-RISE ABOVE 10 FLOORS IN HYDERABAD/CURE MUST PASS THIS CHECK!** (Builders who don't know about this Jan/March 2026 rule get rejected immediately!)

```python
# INPUTS:
#   proposal.is_high_rise  # height_m >= 21.0
#   proposal.total_above_ground_floors  # int
#   proposal.bua_floors_11_to_20_sqm  # float (sum of BUA on floors > 10 when total_floors <= 20, or confirm slab interpretation below)
#   proposal.bua_above_floor_10_total_sqm  # float
#   proposal.bua_above_floor_20_total_sqm  # float

# EXACT STATUTORY WORDING OF G.O.Ms.No.95 Clause 5(vi), Page 2 (Substituting Rule 17(f)(xii) of G.O.Ms.No.16):
#   (a) "In case of High-Rise Buildings above 10 floors and up to 20 floors,
#        3% of total built-up area above 10 floors shall be loaded with TDR utilization."
#   (b) "In case of High-Rise Buildings above 20 floors,
#        5% of total built-up area above 20 floors shall be loaded with TDR utilization."
#   (c) "50% of TDR shall be submitted at the time of grant of building permission."
#   (d) "Remaining 50% shall be submitted prior to issue of Occupancy Certificate."

IF proposal.is_high_rise == True AND proposal.total_above_ground_floors > 10:
    IF 11 <= proposal.total_above_ground_floors <= 20:
        mandatory_tdr_bua_sqm = 0.03 * proposal.bua_above_floor_10_total_sqm
    ELIF proposal.total_above_ground_floors > 20:
        # Note: Check if 3% on floors 11-20 + 5% above 20 OR literal Clause (b) 5% of total BUA above 20 floors:
        # Literal Clause 5(vi)(b): 5% of total built-up area above 20 floors (flag if telescoping 3% on 11-20 is also applied by scrutiny officer)
        mandatory_tdr_bua_sqm_literal = 0.05 * proposal.bua_above_floor_20_total_sqm
        mandatory_tdr_bua_sqm_telescopic = (0.03 * proposal.bua_floors_11_to_20_sqm) + (0.05 * proposal.bua_above_floor_20_total_sqm)

    min_tdr_at_building_permit_sqm = 0.50 * mandatory_tdr_bua_sqm
    min_tdr_before_oc_sqm = 0.50 * mandatory_tdr_bua_sqm

    IF proposal.tdr_submitted_at_permit_sqm < min_tdr_at_building_permit_sqm:
        FAIL(
            f"Mandatory High-Rise TDR Shortfall under G.O.Ms.No.95 dt 21-03-2026 Clause 5(vi) (Rule 17(f)(xii), Page 2): "
            f"At least 50% of mandatory TDR ({min_tdr_at_building_permit_sqm:.2f} sq.m) must be submitted at Building Permission stage, "
            f"and remaining 50% prior to Occupancy Certificate."
        )
```
