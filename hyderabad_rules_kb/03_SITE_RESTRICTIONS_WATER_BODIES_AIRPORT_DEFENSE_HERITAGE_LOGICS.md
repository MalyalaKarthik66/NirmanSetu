# 03 — Site Restrictions: Water Bodies (HYDRAA/FTL), G.O.111, Airport, Defense, Heritage & Banjara/Jubilee Hills Logics

> **Primary Legal Sources:**
> - `G.O.Ms.No. 168, MA&UD` dated `07.04.2012`, **Rule 3**, Pages 4–7 & `Annexure-VII`, Page 324 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf))
> - `G.O.Ms.No. 7, MA&UD` dated `05.01.2016`, Amendments 1–5, Pages 2–3 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/3_GOMsNo_7_MA_UD_dt_05012016.pdf))
> - `G.O.Ms.No. 14, MA&UD` dated `24.01.2022`, Page 1 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.14-MA%26UD-dt.24.01.2022-amendment-to-buildingrules.pdf))
> - `G.O.Ms.No. 16, MA&UD` dated `16.01.2026`, Pages 1–3 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.16_TDR_policy_16-01-2026.pdf))
> - `G.O.Ms.No. 111, MA&UD` dated `08.03.1996`, Pages 1–5 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/39_GOMsNo_111_MA_UD_dt_08031996.pdf))
> - `G.O.Ms.No. 336, MA&UD` dated `25.07.1995`, Pages 1–3 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/O_5_GOMsNo_336_MA_UD_dt_25071995.pdf))
> - `G.O.Ms.No. 393, MA&UD` dated `14.08.2013`, Pages 1–4 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/14_GOMsNo_393_MA_UD_dt_14082013.pdf))
> - `BuildNow Line Departments Requirements` (`https://buildnow.telangana.gov.in/departments/`)

---

## 1. Water Bodies, FTL, MFL, Nalas & HYDRAA Buffer Zones (`Rule 3(a)`) (`LOGIC-SITE-001` to `008`)

1. **`LOGIC-SITE-001` (Inside FTL / MFL / River or Nala Bed / Shikam Land — HARD REJECT):**
   * `IF plot.overlaps_water_body_bed_or_ftl_or_mfl == True:`
   * **VERDICT:** `HARD_FAIL` (unless applicant surrenders the FTL/MFL-affected part free of cost under `G.O.Ms.No. 16/2026` and builds strictly outside the Buffer Zone on remaining balance patta land!).
   * **Citation:** `Rule 3(a)(i)`, `G.O.Ms.No. 168/2012` p. 4; `BuildNow FAQ` Line 275; NGT Order dt 13.08.2021 cited in `G.O.Ms.No. 16/2026` p. 1.

2. **`LOGIC-SITE-002` (Mandatory No-Construction Recreational / Green Buffer Widths — `Rule 3(a)(ii)` + `G.O.7/2016` Amendment-1):**
   * Depending on the adjacent water body type, **NO building activity** is permitted within `required_buffer_m` measured outward from the certified FTL / River / Nala boundary:

   | Water Body Type | Condition | Mandatory No-Build Buffer (`required_buffer_m`) | Allowed Inside Buffer | Citation |
   | :--- | :--- | :---: | :--- | :--- |
   | **River (e.g., Musi River)** | Inside Municipal Corp / Municipality / NP / **HMDA / UDA limits** *(amended by G.O.7/2016 p. 2)* | **50.0 m** | Min 12m road where feasible; open greenery | `Rule 3(a)(ii)(1)` as amended by `G.O.7/2016` Amend-1, p. 2 |
   | **River** | Outside ULB / HMDA / UDA limits | **100.0 m** | Min 12m road where feasible; open greenery | `Rule 3(a)(ii)(1)`, `G.O.168` p. 4 |
   | **Lake / Tank / Cheruvu / Kunta** | Water body area **≥ 10 Hectares (24.71 Acres)** | **30.0 m** from FTL | 12m ring road/promenade OR **12-feet (3.66m) walking/cycling track** (`G.O.7/2016` Amend-2) | `Rule 3(a)(ii)(2)` p. 4 + `G.O.7/2016` Amend-2 p. 2 |
   | **Lake / Tank / Kunta / Shikam** | Water body area **< 10 Hectares** | **9.0 m** from FTL | Recreational green belt only | `Rule 3(a)(ii)(3)`, `G.O.168` p. 4 |
   | **Canal / Vagu / Nala / Storm Water Drain** | Defined width **> 10.0 m** | **9.0 m** from boundary | Green buffer *(Note: In ORRGC Reg 8(iii)(a) p. 7, total canal+buffer space min 15m)* | `Rule 3(a)(ii)(4)`, `G.O.168` p. 4 |
   | **Canal / Vagu / Nala / Storm Water Drain** | Defined width **≤ 10.0 m** | **2.0 m** from boundary | Green buffer | `Rule 3(a)(ii)(5)`, `G.O.168` p. 4 |

3. **`LOGIC-SITE-003` (Buffer Zone vs. Building Setback Non-Overlap Trap! — `Rule 3(a)(iii)(3)` p. 4 & `Lr.No.20687/M1/2013`):**
   * **CRITICAL TRAP:** Architects frequently count the 9m or 30m lake buffer *as* their mandatory building setback. **THAT IS ILLEGAL!**
   * `Rule 3(a)(iii)(3)` explicitly states: *"The above buffer zone to be left **may be reckoned as part of tot lot or organized open space and NOT for setback requirements**."*
   * **Exact Formula:** `min_distance_from_ftl_to_building_wall_m = required_water_buffer_m + required_building_setback_m` (unless setback relaxation is specifically availed against surrendered FTL/buffer land via TDR concession under `G.O.Ms.No. 16/2026` Rule 17(f)(vi)(b) p. 2!).

4. **`LOGIC-SITE-004` (Irrigation & Revenue NOC Trigger + 2026 Final-FTL Exemption):**
   * `IF plot.abuts_water_body == True (within ~200m of lake/river/nala):`
     * Must obtain **Irrigation Dept FTL NOC** + **Revenue Dept FTL NOC** (`BuildNow FAQ` Line 279; SLA 10 days each).
     * **2026 Exception (`G.O.Ms.No. 16/2026` Rule 17(f)(x), Page 3):** For CURE TDR/lake conservation cases where **Final FTL Notification has already been issued**, Irrigation NOC shall **NOT** be insisted upon!

5. **`LOGIC-SITE-005` (HMWSSB / Mission Bhagiratha Water Pipeline Proximity):**
   * `IF plot.in_vicinity_of_major_water_pipeline == True AND NOT has_hmwssb_pipeline_noc:` -> `FAIL_MISSING_NOC("Prior permission from HMWSSB / Mission Bhagiratha mandatory per BuildNow Departments.")`

---

## 2. G.O.Ms.No. 111 Osmansagar & Himayatsagar 10 km Catchment (`LOGIC-SITE-010` to `013`)

* **Legal Status in Dec 2026:** **ACTIVE & LEGALLY IN FORCE** (High Court of Telangana undertaking continues; `Rule 3(a)(iv)` of `G.O.168` p. 4 & `MDP-2031` Bio-Conservation Zone `S3` p. 16).
* **Trigger:** `plot.revenue_village IN GO_111_84_VILLAGES` (covering 84 villages across **Moinabad, Shamshabad, Rajendranagar, Shankarpally, Chevella, Shabad, and Kothur** mandals — e.g., *Aziznagar, Chilkur, Himayatnagar, Gandipet/Khanapur, Vattinagulapally, Janwada, Mokila border/Shankarpally villages, Shamshabad, Kotwalguda, Tondapalli, Narkhuda, Sultanpalli, Peddashapur, Palmakula*, etc. — full 84-village list on `G.O.111/1996` pp. 4–5):
  1. **`LOGIC-SITE-010` (Prohibited Occupancies):** Polluting industries (100% ban upstream & downstream within 10km), **Major Hotels**, Residential Colonies / Commercial layouts generating pollution, and **ALL High-Rise Buildings (`Annexure-II Outside MCH Item B`, `G.O.168` p. 32)** = **`HARD_FAIL`**!
  2. **`LOGIC-SITE-011` (FSI & Open Space Cap in Permitted Residential Use Zone):**
     * `IF proposed_fsi > 0.50 THEN FAIL("Maximum permissible FSI in G.O.Ms.No.111 catchment villages is restricted to 1:0.5 (0.50) per Clause 3(i)(c), Page 2.")`
     * `IF open_space_and_roads_pct < 60.0 (for village layout) THEN FAIL("Minimum 60% of total area must be kept as open space and roads in G.O.111 catchment per Clause 3(i)(a), Page 2.")`
  3. **`LOGIC-SITE-012` (Osmansagar–Asifnagar Raw Water Conduit 100-ft Ban — Clause 3(ii), Page 2):**
     * `IF plot.distance_from_osmansagar_asifnagar_conduit_ft <= 100.0:` -> **`HARD_FAIL` ("No building or layout permission allowed within 100 ft (30.48m) of Osmansagar–Asifnagar raw water conduit boundary; requires 9m road + green belt buffer and zero sewage discharge toward conduit.")**

---

## 3. Banjara Hills & Jubilee Hills Special Regulations (`Rule 3(j)` + `G.O.7/2016` + `G.O.14/2022`) (`LOGIC-SITE-020` to `024`)

Applies when `plot.in_banjara_jubilee_ward8_blocks_1_2_3part == True`:

```python
# Ordered from most specific exception to general cap:

# 1. G.O.Ms.No.14 dt 24-01-2022 (Rule 3(j)(vii), Page 1) — 7.5+ Acre Mega-Site Exemption!
IF plot.area_acres >= 7.5:  # (>= 30,351.4 sq.m)
    max_height_m = "NO_SPECIAL_CAP (Governed by Table-IV road width, setbacks, AAI NOC & Fire NOC)"

# 2. G.O.Ms.No.7 dt 05-01-2016 Amendment-5 (Rule 3(j)(vi), Pages 2-3) — KBR Park Necklace Road Exemption!
ELIF plot.abuts_road_all_around_kbr_park == True:
    IF applicant.surrenders_srdp_road_widening_land_free == True:
        max_height_m = "NO_SPECIAL_CAP (Governed by High-Rise Table-IV road width & setbacks)"
    ELSE:
        FAIL("KBR Park height relaxation requires surrendering required land for road widening / SRDP free of cost.")

# 3. Rule 3(j)(iii) (G.O.168 Page 7) — Jubilee Hills Co-op House Building Society & Prashasan Nagar CHBS!
ELIF plot.layout IN ["JUBILEE_HILLS_CHBS", "PRASHASAN_NAGAR_CHBS"]:
    max_height_excl_stilt_m = 10.0
    max_far = 1.0
    IF proposal.height_excl_stilt_m > 10.0 OR proposal.far > 1.0:
        FAIL("In Jubilee Hills CHBS / Prashasan Nagar CHBS, height is capped at 10m (excluding stilt) and maximum FAR is 1:1 (Rule 3(j)(iii), G.O.168 p. 7).")

# 4. Rule 3(j)(iv) (G.O.168 Page 7) — Banjara Hills Road No. 1, 2, 3 & Jubilee Hills Road No. 36!
ELIF plot.abutting_road_name IN ["BANJARA_HILLS_RD_1", "BANJARA_HILLS_RD_2", "BANJARA_HILLS_RD_3", "JUBILEE_HILLS_RD_36"]:
    IF plot.road_widening_land_surrendered_free == True:
        max_height_m = 30.0
    ELSE:
        max_height_m = 15.0  # 30m relaxation ONLY if land surrendered free of cost for road widening!

# 5. Rule 3(j)(i)-(ii) Table-I (G.O.168 Page 7) — Default Banjara Hills & Jubilee Hills Cap!
ELSE:
    IF plot.road_width_m < 12.0:
        max_height_m = 10.0  # Rule 3(j)(ii): height > 10m permitted ONLY if road >= 12m!
    ELSE:
        max_height_m = 15.0  # Table-I: 15m (INCLUDING Stilt floor for Res/Apartments; 15m for Commercial/Institutional!)
```
> **Subtle Trap in Table-I (`G.O.168` Page 7):** Notice that while `Rule 5(c)` normally *excludes* the stilt floor from permissible height, **Table-I Sl.No.1 for Banjara Hills / Jubilee Hills Residential explicitly says `15m (Including Stilt floor)`**, whereas `Rule 3(j)(iii)` for Jubilee Hills CHBS says `10m excluding stilt`! Checking that exact distinction proves true clause-level intelligence.

---

## 4. Aviation Restrictions: RGIA Shamshabad, Begumpet & Hakimpet Air Force Station (`LOGIC-SITE-030` to `036`)

1. **`LOGIC-SITE-030` (1 km Airport Perimeter High-Rise Ban — `G.O.168` Annexure-II Page 32):**
   * `IF plot.distance_from_rgia_shamshabad_boundary_m <= 1000.0 AND proposal.height_m >= 21.0:` -> **`FAIL` ("High-rise buildings prohibited within 1 km of International Airport Shamshabad boundary.")**
2. **`LOGIC-SITE-031` (Military Airport 1000m Total Ban Without Prior Clearance — `Rule 3(d)(i)(4)` p. 5):**
   * `IF plot.distance_from_military_airport_boundary_m <= 1000.0 AND NOT has_military_airport_noc:` -> **`FAIL_MISSING_NOC` ("No building allowed within 1000m of Military Airport boundary (Hakimpet / Dundigal / Begumpet IAF enclave) without prior Military Airport Authority clearance.")**
3. **`LOGIC-SITE-032` (Hakimpet Air Force Station 4 Air Funnel Zones — `G.O.Ms.No. 336/1995`, Pages 1 & 3):**
   * Applies to notified survey numbers in **Yapral, Pothaipally, Thumkunta, Kompally, Singaipally, Kowkur, and Jawaharnagar**:
     * **0 to 1.0 km in Air Funnel:** `max_height_m = 7.0` + Special IAF NOC mandatory!
     * **1.0 km to 4.0 km (remaining 3.0 km) in Air Funnel:** `max_height_m = 15.0` + Special IAF NOC mandatory!
     * **Prohibited Uses in Funnel:** Butcheries, Tanneries, Refuse Dump Sites = **`HARD_FAIL`**.
4. **`LOGIC-SITE-033` (Civil Aviation AAI Height Referral & CCZM — `Rule 3(d)(i)(1)-(3)` p. 5 & `BuildNow Departments` Line 264):**
   * `IF plot.in_aai_air_funnel_or_cczm_zone OR proposal.height_m > 18.0:` Check AAI Colour Coded Zoning Map (CCZM) permissible AMSL elevation (`Site_Ground_Elevation_AMSL + Building_Height_m <= CCZM_Permissible_Top_Elevation_AMSL`); if exceeding CCZM auto-limit or within funnel, **AAI Height Clearance NOC** is mandatory! (Any mast/antenna `>152m` even beyond `22 km` from ARP requires Civil Aviation clearance).
5. **`LOGIC-SITE-034` (Airport Bird-Hazard & Smoke Radius Bans — `Rule 3(d)(ii)(1)-(3)`, Page 5):**
   * `distance_from_arp_km <= 5.0` -> Mandatory **Civil Aviation pigeon/bird-proofing design** (NO exterior cavities, niches, or bird-nesting ledges!).
   * `distance_from_arp_km <= 8.0` AND `has_chimney_or_smoke_producing_factory == True` -> **`HARD_FAIL`**.
   * `distance_from_arp_km <= 10.0` AND `activity IN ["SLAUGHTER_HOUSE", "BUTCHERY", "MEAT_SHOP", "SOLID_WASTE_DUMP"]` -> **`HARD_FAIL`**.

---

## 5. Defense Establishments & RCI–DRDL Missile Link Road (`LOGIC-SITE-040` to `042`)

1. **`LOGIC-SITE-040` (RCI–DRDL 120m Link Road & 1500m Restricted Development Zone — `G.O.Ms.No. 393/2013`, Pages 2–4):**
   * Covers notified Survey Numbers within **1500m depth on either side of the 5.5 km RCI–DRDL Link Road** across **12 Villages**: *Roshanuddowla, Kothapet (Balapur area), Balapur, Mallapur (Balapur area), Venkatapur, Sultanpur, Renukapur, Chintalkunta, Meerpet, Nadargul, Badangpet, Kurmalguda*:
   * **Inside 120m Link Road RoW (30m carriageway + 45m buffer either side incl. 12m service road):** **`HARD_FAIL` (No construction)**.
   * **Inside 1500m Depth on Either Side:**
     * `IF proposal.occupancy != "RESIDENTIAL" OR proposal.above_ground_floors > 2 (i.e. > G+1) OR proposal.height_m > 6.0:`
     * **`HARD_FAIL` ("Site falls in RCI–DRDL 1500m Restricted Development Zone (G.O.Ms.No.393 dt 14-08-2013, Page 3): ONLY residential buildings of Ground + 1 floor not exceeding 6.0m height are permitted!")**
2. **`LOGIC-SITE-041` (General Defense 500m Proximity — `Rule 3(f)` p. 6 vs `G.O.7/2016` Amendment-4 p. 2 Conflict!):**
   * *Amendment Conflict Nuance:* Original `Rule 3(f)(i)` (and BuildNow `/departments/` Line 284 + LRS `G.O.131/2020` Rule 7(e)) states sites within **500m** of Defense areas require prior Defense NOC, while `G.O.Ms.No. 7/2016` Amendment-4 (p. 2) substituted `Rule 3(f)` stating *"NOC from Defence authorities need not be insisted. However it will be the responsibility of the applicants to follow the applicable rules as prescribed by the Defence authorities"* (e.g., Secunderabad Cantonment / Works of Defence Act 1903 10m/50m/100m/500m notifications), AND `Annexure-II` (p. 32) prohibits High-Rise within **1 km** of Defense Airports/Establishments!
   * **Engine Action:** If `distance_from_defense_boundary_m <= 500`, flag mandatory compliance warning with Works of Defence Act restrictions + `IF height_m >= 21.0 AND distance <= 1000m THEN FAIL / ESCALATE_TO_OFFICER`.

---

## 6. Railways, HT/LT Power Lines, Oil/Gas, Monuments, Heritage, Religious & EIA (`LOGIC-SITE-050` to `058`)

* **`LOGIC-SITE-050` (Railways — `Rule 3(b)` p. 4 as amended by `G.O.7/2016` Amendment-4 p. 2):**
  * Formal Railway NOC is no longer insisted upon for sites abutting railway boundary (`G.O.7/2016`), **PROVIDED** applicant complies with Indian Railways Works Manual safety margin (`30m` from railway boundary, or Flag for Officer/Railway verification if `<30m`).
* **`LOGIC-SITE-051` (Electrical HT / LT / Tower Lines — `Rule 3(c)` pp. 4–5 + `G.O.7/2016` Amendment-3 p. 2):**
  * **High Tension (HT) Line:** `horizontal_clearance_m >= 3.0 AND vertical_clearance_m >= 3.0` (`FAIL` if `<3.0m`).
  * **Low Tension (LT) Line:** `horizontal_clearance_m >= 1.5 AND vertical_clearance_m >= 1.5` (`FAIL` if `<1.5m`).
  * **HT Transmission Tower Line Passing Through Site:** Land directly below tower base width = **No-build Green Belt** + **10.0m wide road on either side** (or where road is infeasible, additional green belt eligible for Road-Widening TDR under `G.O.7/2016` Amendment-3!).
* **`LOGIC-SITE-052` (Oil / Gas Pipelines — `Rule 3(g)` p. 6):**
  * `IF plot.near_oil_or_gas_pipeline == True:` Mandatory RoW safety clearance & NOC from respective Oil/Gas Authority.
* **`LOGIC-SITE-053` (ASI Protected Monuments — `Rule 3(h)(i)-(ii)` p. 6):**
  * `distance_from_asi_monument_m <= 100.0` (e.g., Charminar, Golconda Fort, Qutb Shahi Tombs ASI boundaries) -> **`HARD_FAIL` (Prohibited Area — ZERO construction allowed!)**.
  * `100.0 < distance_from_asi_monument_m <= 200.0` -> **`FAIL_IF_MISSING_NOC` (Regulated Area — Prior Permission from National Monuments Authority [NMA] mandatory!)**.
* **`LOGIC-SITE-054` (Notified Heritage Structures/Precincts — `Rule 3(h)(iii)-(iv)` p. 6):**
  * `IF plot.is_or_abuts_notified_heritage_structure:` Prior clearance from **Heritage Conservation Committee / HMDA** mandatory.
* **`LOGIC-SITE-055` (Notified Religious Structures — `Rule 3(i)` p. 6 & `Annexure-VII` p. 324, e.g., Sri Balaji Temple Chilkur & notified temples/mosques):**
  * `IF distance_from_notified_religious_structure_m <= 100.0 AND proposal.height_m > 10.0:` -> **`FAIL` ("Within 100m radius of a notified religious structure, building height cannot exceed 10.0m.")**
  * `IF 100.0 < distance_from_notified_religious_structure_m <= 300.0 AND proposal.height_m >= 21.0 (High-Rise):` -> **`FAIL` ("Between 100m and 300m of a notified religious structure, ONLY non-high-rise structures are allowed.")**
* **`LOGIC-SITE-056` (SEIAA Environmental Clearance — `Rule 3(e)` pp. 5–6 + `G.O.143/2024` Amendment-1 p. 1):**
  * `IF 20000.0 <= proposal.total_covered_bua_sqm < 150000.0:` -> **Mandatory Prior Environmental Clearance (EC — Category B2/B)** from **SEIAA, Telangana (TGPCB)**!
  * `IF proposal.total_covered_bua_sqm >= 150000.0 OR proposal.site_area_hectares >= 50.0 (including Industrial Sheds per G.O.143/2024):` -> **Mandatory Prior Environmental Clearance (EC — Category B1 EIA Appraisal)** from **SEIAA**!
