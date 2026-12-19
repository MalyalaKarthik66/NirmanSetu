# 01 — Jurisdiction, Sanctioning Authority & Approval Pathway Logics (2026 CURE & BuildNow Regime)

> **Primary Legal Sources:**
> - `G.O.Ms.No. 55, MA&UD` dated `11.02.2026`, Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO.Ms.No.55_11-02-2026.pdf)) — Reorganisation of Core Urban Region (CURE) into 3 Municipal Corporations.
> - `G.O.Ms.No. 45, MA&UD` dated `05.02.2026`, Pages 1–2 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO.Ms.No.45_Dt_05.02.2026.pdf)) — Delegation of Building & Layout Permission Powers between ULBs and HMDA in CURE.
> - `G.O.Ms.No. 69, MA&UD` dated `12.03.2025`, Pages 1–5 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.69_FCDA_GO_12-03-2025.pdf)) — Constitution of Future City Development Authority (FCDA) across 56 Revenue Villages.
> - `TG-bPASS Act, 2020 (Act 12 of 2020)` ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/43_TS_bPASS_Act_12_of_2020.pdf)), `G.O.Ms.No. 62, MA&UD` dated `21.03.2020`, Pages 2–4 ([Official PDF](https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/6_GOMsNo_62_MA_UD_dt_21032020.pdf)), and `BuildNow Official Portal Timelines & Home Notices` (`https://buildnow.telangana.gov.in/timelines/`).

---

## 1. Portal Transition Guardrail (`LOGIC-JUR-001`)

* **Rule:** Per BuildNow Official Portal Notice (`buildnow.telangana.gov.in`), `TG-bPASS` permanently closed for new/pending submissions after **15 December 2025**. All fresh applications in Hyderabad/Telangana MUST be filed on **BuildNow** (`https://buildnow.telangana.gov.in`).
* **LTP License Guardrail (`LOGIC-JUR-002`):** Per `Circular Memo No. 7860/2026/Plg` dated `01.10.2026`, any Architect / Engineer / Structural Engineer / Licensed Technical Personnel (LTP) signing plans after **30 November 2026** MUST hold a digitized online BuildNow LTP license (`https://ltp.buildnow.telangana.gov.in/`).
  * `IF application_date > "2026-11-30" AND ltp_buildnow_digitized == False THEN FAIL("LTP license not digitized on BuildNow portal per Circular Memo No. 7860/2026/Plg dt 01-10-2026.")`

---

## 2. Location-to-Municipal Corporation & Planning Authority Resolution (`LOGIC-JUR-010` to `016`)

Effective **11 February 2026**, "Hyderabad / GHMC" is no longer a single municipal corporation. Under `G.O.Ms.No. 264` (03.12.2025), `G.O.Ms.No. 292` (24.12.2025), and `G.O.Ms.No. 55` (11.02.2026), the Core Urban Region (CURE, subsuming 27 erstwhile ULBs up to ORR) is split into **three independent Municipal Corporations**:

### Table 1.1: CURE Zone-to-Corporation Mapping (`G.O.Ms.No. 55` dt 11.02.2026, Clause 3, Page 1)

| Administrative Zone (CURE) | Representative Localities / Corridors | Assigned Municipal Corporation (Effective 11-02-2026) |
| :--- | :--- | :--- |
| **Serilingampally Zone** | Gachibowli, Madhapur, Kondapur, Miyapur, Chandanagar, Hafeezpet, Nanakramguda, Raidurg, Nallagandla, Tellapur | **Cyberabad Municipal Corporation** (`Clause 3(i)`) |
| **Kukatpally Zone** | Kukatpally, KPHB, Moosapet, Balanagar, Nizampet, Bachupally, Pragathi Nagar | **Cyberabad Municipal Corporation** (`Clause 3(i)`) |
| **Qutbullapur Zone** | Qutbullapur, Jeedimetla, Kompally, Suchitra, Dundigal, Medchal corridor inside CURE, Bowrampet | **Cyberabad Municipal Corporation** (`Clause 3(i)`) |
| **Malkajgiri Zone** | Malkajgiri, Alwal, Yapral, Sainikpuri, Kapra, AS Rao Nagar, Dammaiguda, Nagaram, Jawaharnagar | **Malkajgiri Municipal Corporation** (`Clause 3(ii)`) |
| **Uppal Zone** | Uppal, Habsiguda, Nacharam, Mallapur, Boduppal, Peerzadiguda, Medipally, Pocharam, Ghatkesar corridor | **Malkajgiri Municipal Corporation** (`Clause 3(ii)`) |
| **L.B. Nagar Zone** | L.B. Nagar, Vanasthalipuram, Hayathnagar, Nagole, Kothapet, Dilsukhnagar (east), Saroornagar, Badangpet, Meerpet, Turkayamjal, Adibatla corridor | **Malkajgiri Municipal Corporation** (`Clause 3(ii)`) |
| **Khairatabad Zone** | Banjara Hills, Jubilee Hills, Khairatabad, Punjagutta, Somajiguda, Ameerpet, Mehdipatnam, Himayatnagar | **Greater Hyderabad Municipal Corporation (GHMC)** (`Clause 3(iii)`) |
| **Secunderabad Zone** | Secunderabad, Begumpet, Marredpally, Trimulgherry, Bowenpally, Tarnaka, Amberpet, Musheerabad | **Greater Hyderabad Municipal Corporation (GHMC)** (`Clause 3(iii)`) |
| **Charminar Zone** | Charminar, Old City, Malakpet, Santoshnagar, Saidabad, Yakutpura, Chandrayangutta, Falaknuma | **Greater Hyderabad Municipal Corporation (GHMC)** (`Clause 3(iii)`) |
| **Golconda Zone** | Golconda, Tolichowki, Shaikpet, Manikonda, Narsingi, Puppalaguda, Kokapet, Gandipet, Karwan, Asifnagar | **Greater Hyderabad Municipal Corporation (GHMC)** (`Clause 3(iii)`) |
| **Rajendranagar Zone** | Rajendranagar, Attapur, Bandlaguda Jagir, Kismatpur, Shivarampally, Budvel | **Greater Hyderabad Municipal Corporation (GHMC)** (`Clause 3(iii)`) |
| **Shamshabad Zone** | Shamshabad, RGIA Airport belt, Jalpally, Pahadi Shareef, Tukkuguda (CURE part), Mamidipally | **Greater Hyderabad Municipal Corporation (GHMC)** (`Clause 3(iii)`) |

### Deterministic Sanctioning Authority Decision Tree (`LOGIC-JUR-011` to `016`)

```python
# INPUTS:
#   plot.mandal, plot.revenue_village, plot.cure_zone, plot.in_cure_region, plot.in_hmda_region
#   proposal.application_type  # "BUILDING_PERMISSION" | "LAYOUT_APPROVAL"
#   proposal.above_ground_floors  # int (excluding cellar/basement; verify stilt rules)
#   proposal.height_m  # float

# LOGIC-JUR-011: Future City Development Authority (FCDA) Override (G.O.Ms.No.69 dt 12-03-2025, pp. 4-5)
IF (plot.mandal, plot.revenue_village) IN FCDA_56_VILLAGES:
    planning_authority = "FCDA (Future City Development Authority)"
    sanctioning_authority = "Commissioner, FCDA"
    applicable_rules = "Telangana Building Rules 2012 + FCDA Special Area Development Stipulations"
    # Note: 36 villages were explicitly excluded from HMDA vide G.O.Ms.No.68 dt 12-03-2025.

# LOGIC-JUR-012: Core Urban Region (CURE) Building vs Layout & 10-Floor Split (G.O.Ms.No.45 dt 05-02-2026, Clause 5, pp. 1-2)
ELIF plot.in_cure_region == True:
    ulb_corp = map_zone_to_corporation(plot.cure_zone)  # GHMC | Cyberabad MC | Malkajgiri MC (G.O.Ms.No.55)
    fee_schedule = "GHMC Uniform Fee Structure (G.O.Ms.No.45 Clause 5(iv))"
    building_rules_regime = "GHMC Column of G.O.Ms.No.168 & Amendments (G.O.Ms.No.45 Clause 5(iii))"

    IF proposal.application_type == "LAYOUT_APPROVAL":
        # G.O.Ms.No.45 Clause 5(i)(b), Page 1:
        sanctioning_authority = "HMDA (Metropolitan Commissioner, HMDA)"
    ELIF proposal.above_ground_floors <= 10:
        # G.O.Ms.No.45 Clause 5(i)(a), Page 1:
        sanctioning_authority = f"Commissioner, {ulb_corp}"
    ELSE:  # proposal.above_ground_floors > 10
        # G.O.Ms.No.45 Clause 5(i)(a) read with Clause 5(v), Pages 1-2:
        sanctioning_authority = f"HMDA (with ULB-HMDA Revenue Sharing with {ulb_corp})"

# LOGIC-JUR-013: HMDA Area Outside CURE (Extended HMR up to expanded HMDA limits, G.O.Ms.No.68 dt 12-03-2025)
ELIF plot.in_hmda_region == True AND plot.in_cure_region == False:
    planning_authority = "HMDA"
    IF proposal.application_type == "LAYOUT_APPROVAL":
        # BuildNow FAQ Line 243: District Level Committee <= 2.50 Acres, State Level / HMDA > 2.50 Acres
        sanctioning_authority = "HMDA / BuildNow Layout Committee"
    ELIF proposal.height_m >= 21.0 OR proposal.plot_area_sqm > 1000:
        # Rule 23(a) & Rule 24(b) of G.O.Ms.No.168, pp. 26-27
        sanctioning_authority = "Metropolitan Commissioner, HMDA (via High Rise Building Committee if >= 21m)"
    ELSE:
        sanctioning_authority = "Concerned Municipality / Gram Panchayat within HMDA under BuildNow delegation"

# LOGIC-JUR-014: Ambiguous Boundary / Missing Coordinates Escalation
ELSE:
    ESCALATE_TO_OFFICER(
        code="ESC-JUR-001",
        reason="Plot survey number / geo-coordinates lie near CURE / HMDA / FCDA boundary or lack verified zone mapping.",
        authority="Town Planning Officer (BuildNow Jurisdiction Helpdesk)"
    )
```

> **FCDA 56 Revenue Villages Lookup List (`G.O.Ms.No. 69` dt 12.03.2025, Pages 4–5):**
> - **Amangal Mandal (2):** Konapur, Ramanuthula.
> - **Ibrahimpatnam Mandal (7):** Kappapahad, Pocharam, Ramreddyguda, Toolekalan, Turkaguda, Yeliminedu, Yerrakunta.
> - **Kadthal Mandal (8):** Tadlakalva, Cherikonda Pattikalwakurthy, Cherikonda Pattipadkal, Ekrajguda, Kadthal, Karkalpahad, Mudwin, Dasarlapally.
> - **Kandukur Mandal (18):** Annojiguda, Debbadaguda, Gudoor, Gummadavalle, Kandukur, Kothur, Gafoornagar, Lemoor, Madhapur (Kandukur), Meerkhanpet, Mohammadnagar, Mucherla, Panjaguda, Rachloor, Sarvaravulapalle, Thimmaipalle, Timmapur.
> - **Maheshwaram Mandal (2):** Mohabatnagar, Thummaloor.
> - **Manchal Mandal (3):** Agapally, Nomula, Mallikarjunaguda.
> - **Yacharam Mandal (16):** Chowderpalle, Gungal, Kothapalle, Kurmidda, Medpalle, Malkizguda, Mogullavampu, Nakkarta, Nanaknagar, Nandiwanaparthy, Nazdik Singaram, Thakkellapally, Thatiparthy, Tulekhurd, Yacharam, Chinthapatla, Nallavelly.

---

## 3. Approval Pathway & SLA Timeline Engine (`LOGIC-PATH-001` to `008`)

Every building proposal MUST first be routed into one of **three statutory BuildNow / TG-bPASS pathways** (`TG-bPASS Act, 2020`, `G.O.Ms.No. 62/2020` Pages 2–4, `BuildNow Timelines` Page):

### Condition Disqualifiers from Instant Pathways (`DISQUALIFIED_FROM_INSTANT`)
An application **CANNOT** use *Instant Registration* or *Instant Approval* and **MUST** route to **Single Window Scrutiny** (or **Hard Reject** if prohibited) if **ANY** of the following is `True`:
1. `proposal.occupancy != "INDIVIDUAL_RESIDENTIAL"` (e.g., Apartments/Group Housing, Commercial, Hotel, Hospital, School, Mall, Multiplex, Industrial, Mixed-Use).
2. `plot.in_unapproved_layout_after_cutoff == True` (`G.O.Ms.No. 62/2020` Rule 23(b)(i)(i)(1) & `Rule 23(b)(ii)(d)`, Page 3).
3. `plot.falls_in_rule_3_restricted_zone == True` (Water body FTL/buffer, ASI monument ≤200m, Airport restricted funnel, Defense ≤500m / RCI-DRDL, Heritage, Religious ≤300m, HT line crossing, G.O.111 catchment — `G.O.Ms.No. 62/2020` Page 3).
4. `plot.affected_by_masterplan_road_or_nala_widening == True` (`TG-bPASS Building Permission Categories`, Line 24).
5. `proposal.uses_tdr == True` OR `proposal.claims_setback_transfer == True` (`TG-bPASS Categories`, Line 24).
6. `plot.is_subdivided_from_larger_75sqyd_plot_to_evade_permission == True` (`G.O.Ms.No. 62/2020` Rule 23(b)(i)(g), Page 2 — explicit anti-evasion rule!).
7. `plot.land_type IN ["GOVERNMENT_LAND", "ASSIGNED_LAND_WITHOUT_COLLECTOR_NOC", "PROHIBITORY_REGISTER_22A", "LAYOUT_OPEN_SPACE", "PARK", "SHIKAM_FTL"]`.

### Pathway Selection Matrix

| Pathway ID | Exact Eligibility Conditions | Fee & Plan Requirement | Statutory SLA Timeline | Occupancy Certificate (OC) Rule | Source Citation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`PATH-1: INSTANT_REGISTRATION`** | `occupancy == "INDIVIDUAL_RESIDENTIAL"` AND `plot_area_sqm <= 62.71` (`≤ 75 sq.yds`) AND `height_m <= 7.0` (`Ground` or `G+1`) AND `NOT DISQUALIFIED_FROM_INSTANT` | **₹1 token registration fee**; Self-Certification + Front Site Photo + Sale/Link Deeds + Geo-location. No building permission required. | **Instant Certificate** (15-day post-verification window) | **OC Exempted** (`Rule 26`, `G.O.62/2020` p. 2) | `G.O.Ms.No.62/2020` p. 2; `BuildNow FAQ` Line 259; `BuildNow Timelines` A1 |
| **`PATH-2: INSTANT_APPROVAL`** | `occupancy == "INDIVIDUAL_RESIDENTIAL"` AND `62.71 < plot_area_sqm <= 500.0` AND `height_m <= 10.0` (excl. stilt where permissible) AND `NOT DISQUALIFIED_FROM_INSTANT` | Prescribed fee online + Self-Certification + Undertaking u/s 174 + Ownership/Link deeds + Front photo. *(DCR drawing mandatory only if applicant wants digitally signed plan; bank loans valid without signed plan per `Memo 6120/2020` dt 28-01-2021).* | **Instant Online Permit** (Post-verification by District Committee within **21 Days**; `BuildNow SLA: 15 Days`) | **OC Exempt** if `plot_area_sqm <= 200` & `height_m <= 7.0`; **Instant Self-Certified OC** if `200 < plot_area_sqm <= 500` & `height_m <= 10.0` | `G.O.Ms.No.62/2020` pp. 3–5; `Memo 6120/2020`; `BuildNow Timelines` A2, C1, C2 |
| **`PATH-3: SINGLE_WINDOW`** | `plot_area_sqm > 500.0` OR `height_m > 10.0` OR `occupancy != "INDIVIDUAL_RESIDENTIAL"` OR `road_widening` OR `uses_tdr` OR `setback_transfer` OR `rule_3_noc_required` | Full Pre-DCR / BuildNow DMV CAD drawings + All requisite ownership, technical, structural & NOC documents + Initial 2% fee (max ₹10,000). | **21 Days** total sanction SLA (`Shortfall notice must be raised within 10 Days`; applicant gets **15 Days** to comply with shortfall or auto-rejected!). **Deemed Approval** on Day 22 if no order passed (revocable within 21 days if misrepresented). | **Mandatory Inspected OC** (`15–21 Days` SLA; `7 Days` decision + `15 Days` mortgage release under `G.O.62/2020` Rule 26(m) p. 5) | `G.O.Ms.No.62/2020` pp. 4–5; `BuildNow Timelines` A3, B, C3; `BuildNow FAQs` Lines 310–324 |

### SLA & Fee Payment Deadline Sub-Rules (`LOGIC-PATH-006` to `008`)
* **`LOGIC-PATH-006` (Shortfall Auto-Rejection):** Once a shortfall is raised (within 10 days of Single Window submission), applicant MUST submit shortfall compliance within **15 days** (`BuildNow FAQ` Lines 313–319). Failure = **Automatic Rejection** (forfeiting initial 2% scrutiny fee up to ₹10,000 under `Rule 19(b)`, `G.O.168` p. 24).
* **`LOGIC-PATH-007` (Fee Intimation Payment Window):** After receiving Fee Intimation Letter, applicant has **15 days** to pay without interest, plus an additional **15 days with 10% interest** (`BuildNow FAQ` Lines 321–323; `20 + 30 days` for DC conditions & mortgage per `BuildNow Timelines` A3.1).
* **`LOGIC-PATH-008` (Departmental NOC Parallel SLAs under BuildNow Timelines Section B):**
  * Airport Height NOC (AAI): **Instant** (via CCZM auto-integration where within permissible colour-coded elevation)
  * Land Use Certificate (HMDA/DTCP): **3 Days**
  * Traffic Police NOC (Petrol Bunk, Multiplex, Cinema Theatre): **10 Days**
  * FTL NOC (Irrigation Dept): **10 Days**
  * FTL NOC (Revenue Dept): **10 Days**
  * Water Feasibility NOC (HMWSSB): **10 Days**
  * Structural Third-Party Proof Check (JNTU / Osmania University): **10 Days**
  * Provisional Fire NOC (Telangana Fire Services): **14 Days**
  * NALA Agricultural-to-Non-Agricultural Land Conversion (Revenue): **14 Days**
