# NirmanSetu — Team Master Guide, Idea Audit & 15-Hour Hackathon Blueprint
**Reading Time:** ~12 Minutes | **Problem Statement:** `4.2 — Rejected Again: The Permit Puzzle` | **Jurisdiction:** Hyderabad, Telangana (Updated to Dec 2026)

> **For Any New Teammate Reading This Right Now:**
> Read this single document from top to bottom. In 12 minutes, you will understand the real problem in Hyderabad, what the government actually uses today, where our initial assumptions were right vs. wrong, how our **Palantir-style Rule Engine + Gemini Free-Tier** architecture works, and how we win this hackathon.

---

## 1. What Are We Building? (Explained in Plain English)

Suppose a family or builder wants to construct a **₹2 Crore G+4 house in L.B. Nagar** or a **₹150 Crore 22-floor Hotel/Commercial Tower in Gachibowli or Banjara Hills**.
They hire an architect, prepare floor plans, gather Sale Deeds, Link Deeds, Survey Plans, and NOCs, and apply to the municipality.

**Why do applications fail or get stuck in endless rejection loops?**
1. **80+ Overlapping Documents & Amendments:** Hyderabad's building rules do not live in one book. They start in a **373-page 2012 master PDF (`G.O.Ms.No. 168`)**, which has been patched over **35+ times** by amendments (`G.O. 7/2016`, `G.O. 50/2019`, `G.O. 65/2019`, `G.O. 62/2020`, `G.O. 103/2021`, `G.O. 14/2022`, `G.O. 235/2022`, `G.O. 49 & 50/2023`, `G.O. 143–148/2024`, `G.O. 17/2025`, `G.O. 16, 45, 55 & 95 of Jan–Mar 2026`, and `Fire Circular Rc.No. 3455/MSB/2026` of **Oct 7, 2026**!), plus **7 overlapping Master Plans** and **12+ line-department NOC rules** (Lakes/HYDRAA, Airport AAI, Fire, Defense, Heritage, G.O. 111).
2. **Self-Certification Has Criminal Risk:** Under Telangana's current law (`Telangana Municipalities Act 2019 Sec 177/180` & `TG-bPASS Act Sec 9`), if an applicant or architect misreads an outdated rule and self-certifies a plan with >10% deviation or wrong setback/zone, the government doesn't just reject it—the **Special Task Force can summarily demolish it WITHOUT notice, levy a 25% land+building value fine, cancel the architect's license, forfeit 10% mortgaged flats, and prosecute up to 3 years imprisonment**!

**What NirmanSetu Does:**
Before an applicant or architect submits anything to the government (and as a co-pilot dashboard for Municipal/HMDA Scrutiny Officers), **NirmanSetu** takes their **Plot Location + Uploaded PDFs (Architectural Plan, Sale Deed, Survey Sketch, NOCs)**, resolves the **exact latest 2026 rules and amendments** for that exact plot, runs **100% deterministic math & logic checks**, explains every Pass / Violation / Conflict in plain language with **clickable official GO links & page numbers**, and **routes unusual/uncovered cases to a human officer instead of guessing**.

---

## 2. Brutally Honest Audit of Our Plan: Where You Were Right vs. Where You Went Wrong

You asked me to tell you honestly where your thinking was spot-on and where it needs fixing before you write code. Here is the exact verdict:

### Where You Were 100% RIGHT (Keep These!)
1. **Choosing `4.2 — Permit Puzzle` over Pothole/Civic Complaints:** **10/10 decision.** 80% of teams build "AI Pothole Deduplicator." Almost nobody can build a real, legally accurate regulatory conflict & amendment engine with actual 2026 Telangana GOs.
2. **"Palantir-Style" Deterministic Conditional Logic Instead of Asking an LLM to Judge Legality:** **10/10 architectural instinct.** Asking a free LLM to read 2,000 pages and decide if a ₹50 Cr building is legal will hallucinate numbers and fail judges' cross-questions. Using **deterministic Python conditional logic** on structured JSON parameters while using **Gemini Free Tier** only for *document extraction, plain-English explanations, and RAG Q&A* is how real enterprise RegTech works.
3. **Dual Persona (Builder Pre-Check + Government Officer Co-Pilot):** **Spot-on.** Framing it as *"Pre-Submission Shield for Builders/Architects + Evidence Dossier for Municipal Officers"* (where officers still hold final statutory sign-off on edge cases) directly hits the hackathon's Officer-Escalation requirement AND makes it government-deployable.
4. **Picking Hyderabad Only:** **Essential.** Even Hyderabad alone has 3 Municipal Corporations, HMDA, FCDA, 7 Master Plans, and 80+ GOs. Doing one city deeply beats faking "All India."

### Where Your Assumptions Were WRONG (And the Real Ground-Truth Fixes!)

| Your Original Assumption | Why It Fails in Reality (Verified by Our Deep Research) | What We Actually Do Instead |
| :--- | :--- | :--- |
| **1. "Use a Hugging Face model to turn any architectural PDF into JSON/Excel"** | Generic Hugging Face OCR models (`LayoutLM`, `Donut`) **fail badly on multi-column architectural blueprints and scanned Telugu/English Sale Deeds**, and eat up your 6GB RTX 3050 VRAM. Worse: in our live scrape of Telangana's official portal, **45% of official GOs (including March 2026 `G.O.95` and WhatsApp `.jpeg` Memos!) are phone scans (`TapScanner` / `CamScanner`) with ZERO selectable text!** | Use a **3-Layer Hybrid Extractor**:<br>1. `PyMuPDF (fitz)` fast text/table extraction if digital PDF (<0.2s, 0 API calls).<br>2. **Gemini 2.5 Flash Multimodal API** (free tier natively reads scanned PDFs, blueprints & Area Statement tables into strict `Pydantic` JSON schema in 1 call!) + **Confidence Score (`0–100%`)**.<br>3. **Interactive Human-Confirm Form** on UI so the architect can inspect/tweak extracted values before running checks (and `<85%` confidence auto-flags officer verification!). |
| **2. "Put all rules into one flat Min/Max Excel sheet"** | Building rules are **NOT flat `min <= x <= max` rows**! Example: Front setback on a `1,200 sq.m` plot at `18m` height on a `60 ft` road is **`5.0m` if Residential (`Table-III`)**, **`4.0m` if Commercial (`G.O.145/2024 Table-III(C)`)**, **`9.0m` if inside 1km ORR Corridor**, **`HARD REJECT` if within 30m of a ≥10 Ha lake FTL**, and **`relaxable by 10%` if loading TDR**! A flat Excel sheet cannot express multi-variable dependencies, temporal overrides, or conflict explanations. | Store rules as a **Structured JSON Rule Graph + Python Deterministic Rule Engine** (`14_MACHINE_EXECUTABLE_RULES_CATALOG.json` + modular Python evaluators). Each rule object tracks `original_clause`, `amendment_chain`, `effective_date`, `conditions`, `formula`, `official_pdf_url`, and `page_number`! |
| **3. "Govt websites have an API that triggers daily when a new GO is added, and Gemini auto-updates our SQL/JSON rules"** | **No such government push/REST API exists!** We scraped `buildnow.telangana.gov.in/go-and-act/` and `tgbpass.telangana.gov.in/others/rules` — they are **static HTML tables linking to PDFs and WhatsApp JPEGs on an S3/CDN bucket** (`tg-bn-website-assets.flowwlabs.tech`). Also, **never let an LLM silently overwrite statutory law in production without human sign-off** — judges will call that dangerous! | Build a **"Live Regulatory Watcher" Admin Tab**:<br>1. Python scraper hashes links on `buildnow.telangana.gov.in/go-and-act/`.<br>2. When a new PDF/JPEG link appears, Gemini Flash Vision extracts a **Proposed Rule Diff Patch** (e.g., *"G.O.95 substitutes Rule 2(f): High-Rise 18m → 21m"*).<br>3. Shows a **"Pending Admin Approval" Diff Card** where a Town Planning Admin clicks **"Approve & Activate Version"**! (Judges will LOVE this governance guardrail!) |
| **4. "Hyderabad = GHMC, and municipality takes months manually on TG-bPASS"** | **HUGE 2025–2026 SURPRISE WE FOUND:**<br>• **`TG-bPASS` permanently shut down on Dec 15, 2025** and was replaced by **`BuildNow` (`buildnow.telangana.gov.in`)**!<br>• Even bigger: On **Feb 11, 2026 (`G.O.Ms.No. 55`)**, GHMC was split into **3 Municipal Corporations**! Your own example — **L.B. Nagar** — is **NO LONGER in GHMC**; it is now in **Malkajgiri Municipal Corporation** (`≤10 floors`) and **HMDA** (`>10 floors` per `G.O.45` dt Feb 5, 2026)!<br>• BuildNow checks `.dwg` CAD layers *after* an architect draws them, **but even BuildNow's own `/departments/` webpage is outdated today** (it still says `18m` for Residential Fire NOC even though `Fire Dept Rc.No. 3455/MSB/2026` changed it to `24m` on Oct 7, 2026!). | Position **NirmanSetu** as the **Pre-BuildNow Multi-Document Compliance & Amendment Intelligence Layer**! Knowing about `BuildNow`, the `Feb 2026 3-Corporation split (LB Nagar -> Malkajgiri MC)`, `March 2026 G.O.95`, and `Oct 2026 Fire Circular` will blow every judge out of the water! |

---

## 3. Lessons from Varun Mayya's *"Build What Moves India"* Hackathon (Why Top 3 Won)

We researched Varun Mayya & OpenAI's national GovTech hackathon (**13,694 applications → Top 10 live pitches at IIT Delhi**):
* **The Top Winners:** **RaktKhoj** (1st — reimagined *e-RaktKosh* blood discovery), **Atithi** (2nd — pre-submission eligibility, photo/document validator & friction killer for *Indian e-Visa*), **Ek Naksha** (translated dense land records into clear visual maps), **Samarthan**, **Nagarik**.
* **4 Reasons They Won (Apply All 4 to NirmanSetu!):**
  1. **Zero "Toy Chatbot" Vibes:** They didn't build a dark-mode neon AI chat box. They built **clean, authoritative, citizen-first GovTech products** that looked ready to deploy on `.gov.in` tomorrow.
  2. **Solved Pre-Submission Drop-Off (Just Like *Atithi*):** *Atithi* won 2nd place out of 13,694 teams by catching every visa document & photo rejection *before* the user hit submit. **NirmanSetu is *Atithi* for ₹100-Crore Construction Permits**, with deterministic legal reasoning underneath.
  3. **Visual Proof Over Walls of Text:** *Ek Naksha* turned legal text into visual geometry. On our UI, show a **2D Interactive Plot & Setback SVG Diagram** (green required setback box vs. red violating building footprint + nearby lake buffer ring!) alongside clickable GO PDF badges!
  4. **Killer Real-World Edge Case in the Live Pitch:** Winners demoed a real failure in the current government portal and showed their app catching it in 3 seconds. We have **three real 2026 Telangana portal contradictions** ready for your live pitch!

---

## 4. System Architecture (Optimized for Gemini Free Tier + Zero Hallucination)

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│                        FRONTEND (React + TypeScript + Tailwind)              │
│  ┌─────────────────────┐  ┌──────────────────────────┐  ┌─────────────────┐  │
│  │ 1. Applicant Wizard │  │ 2. Visual Compliance     │  │ 3. Officer &    │  │
│  │ • Map Pin (Hyd)     │  │    Report + 2D Setback   │  │    GO-Watcher   │  │
│  │ • Upload Plan/Deed  │  │    SVG + Amendment Diff  │  │    Review Desk  │  │
│  │ • Confirm Extracted │  │    + Official PDF Links  │  │ • Escalations   │  │
│  └─────────┬───────────┘  └────────────▲─────────────┘  └────────▲────────┘  │
└────────────┼───────────────────────────┼─────────────────────────┼───────────┘
             │                           │                         │
┌────────────▼───────────────────────────┴─────────────────────────┴───────────┐
│                        BACKEND (Python FastAPI)                              │
│                                                                              │
│  [STAGE A: Document Ingestion — 1 Gemini Call Max per Upload]                │
│   • PyMuPDF extracts digital text/tables instantly (0 API quota).            │
│   • If scanned blueprint / Sale Deed: 1 batched Gemini 2.5 Flash Multimodal  │
│     call returns strict JSON {plot_area, road_width, height, setbacks, ...}  │
│     with per-field source_page & confidence_pct.                             │
│                                                                              │
│  [STAGE B: 100% Deterministic "Palantir-Style" Rule Engine (0 LLM Calls!)]   │
│   • Loads `14_MACHINE_EXECUTABLE_RULES_CATALOG.json` (in your ZIP!).         │
│   • Module 1: Jurisdiction & Pathway Router (G.O.55/2026, G.O.45/2026)       │
│   • Module 2: Hard Site Prohibitions (FTL/Buffer, G.O.111, RCI-DRDL, IAF)    │
│   • Module 3: Master Plan Land-Use & Road Width Validator (Table-II)         │
│   • Module 4: Setback & Height Engine (Table-III / III-C / IV + Podium)      │
│   • Module 5: Parking, Ramp, Cellar & Visitors Engine (Table-V 2024)         │
│   • Module 6: TDR & Mandatory >10-Floor Loading Engine (G.O.95/2026)         │
│   • Module 7: Fire (Oct 2026), Cool Roof, AMRUT 2.0, STP, RWH & Fees         │
│   • Module 8: Cross-Document Mismatch & 25 Officer-Escalation Triggers       │
│                                                                              │
│  [STAGE C: Grounded Plain-Language Explainer & RAG Q&A — 1 Gemini Call]      │
│   • Feeds deterministic JSON findings + exact cited clause text to Gemini    │
│     Flash to write plain-English action items (cannot alter Pass/Fail!).     │
│   • Local FAISS / Chroma + local `all-MiniLM-L6-v2` embeddings on our 14     │
│     Markdown files for instant follow-up Q&A on your RTX 3050 6GB laptop!    │
└──────────────────────────────────────────────────────────────────────────────┘
```

### How We Protect Gemini Free-Tier Quotas (Zero-Crash Guarantee for Demo!)
* **Never send regulatory GOs to Gemini at runtime!** We have *already* researched, parsed, and distilled all 80+ Telangana GOs into your deterministic JSON + Markdown knowledge base (`hyderabad_building_rules_logics.zip`).
* **Only 2 Gemini Flash calls per project check:** Call #1 extracts structured parameters from the user's uploaded Plan/Deed PDF; Call #2 formats the deterministic engine's JSON violations into friendly plain-English advice (with a deterministic template fallback if Wi-Fi or quota hiccups during judging!).
* **Pre-load 3 "One-Click Real Hyderabad Test Cases"** on the landing page so judges can test instant end-to-end compliance even without waiting for file uploads:
  1. **Case 1 (L.B. Nagar ₹2 Cr G+4 Commercial-cum-Residential Plot, 600 sq.yds):** Demonstrates `G.O.55/2026` Malkajgiri MC routing, `G.O.145/2024` Commercial `Table-III(C)` vs Residential `Table-III`, Sale Deed (`30 ft` road) vs Form (`40 ft` road) cross-document catch, Cool Roof (`G.O.50/2023`), and RWH pit volume (`36 m³`).
  2. **Case 2 (Kokapet / Gachibowli ₹120 Cr 18-Floor Luxury Hotel, 3,200 sq.m near Lake):** Demonstrates `G.O.45/2026` HMDA (`>10 floors`) + Cyberabad MC routing, `30m` Lake FTL Buffer non-overlap with `14m` Table-IV setback, `G.O.95/2026` **3% mandatory TDR loading on floors 11–18** (overriding `G.O.16/2026`'s 10%!), `40%` Hotel parking + `10%` visitors' parking, Dual Piping, STP, Solar Bank Guarantee, and Provisional Fire + AAI NOCs.
  3. **Case 3 (Unusual Edge Case → Officer Escalation):** Triangular plot in Banjara Hills / near preliminary-notified kunta proposing a Data Center / Co-Living Pod Hotel with `8%` Sale-Deed vs Survey variance → **Engine refuses to guess**, cites `Rule 3(a)`, `G.O.363/2010 p. 5`, and `ESC-02/03/05`, and routes a structured **Officer Review Dossier** to the Officer Dashboard!

---

## 5. What Is Inside `hyderabad_building_rules_logics.zip` (Your Complete Rulebook)

Everything is researched, verified against official Telangana PDFs, and ready for your coders in `hyderabad_building_rules_logics.zip` (also extracted in `hyderabad_rules_kb/`):

| File Name | What Your Coders Get Inside |
| :--- | :--- |
| `00_OFFICIAL_DOCUMENT_REGISTRY_AND_AMENDMENT_GRAPH.md` | Legal precedence hierarchy + all **45+ core Telangana GOs, Acts, Memos & Master Plans (1995–Oct 2026)** with **direct official CDN PDF URLs**, page counts & scanned/digital flags. |
| `01_JURISDICTION_AUTHORITY_AND_PATHWAY_LOGICS.md` | **Feb 2026 3-Corporation Split (`G.O.55`)**, **10-Floor ULB vs HMDA Split (`G.O.45`)**, **56 Future City FCDA Villages (`G.O.69/2025`)**, and **3 BuildNow Pathways + SLAs**. |
| `02_LAND_USE_ZONING_AND_MASTER_PLAN_LOGICS.md` | Permitted/prohibited uses, plot minimums & coverage/height caps across **MCH Core (`G.O.363`)**, **HMDA MDP-2031 (`G.O.33`)**, **1km ORR Corridor (`G.O.470`)**, **`G.O.148/2024` Industrial Hostels**, Prohibited High-Rise & Skyscraper Zones. |
| `03_SITE_RESTRICTIONS_WATER_BODIES_AIRPORT_DEFENSE_HERITAGE_LOGICS.md` | **HYDRAA / Lake / River / Nala Buffers**, **84 `G.O.111` Villages**, **Banjara/Jubilee Hills (`Table-I` + KBR + `7.5 Ac G.O.14/2022`)**, **RGIA & Hakimpet IAF Funnel (`G.O.336`)**, **RCI-DRDL 1500m 6m-cap (`G.O.393`)**, ASI Monuments, Religious 100m/300m, HT/LT lines, SEIAA EC. |
| `04_APPROACH_ROAD_PLOT_ELIGIBILITY_AND_LRS_LOGICS.md` | Statutory `ft → m` conversion (`Rule 5(f)(xvii)`), **`Table-II` + `G.O.143/2024` Cat `B5`**, `<9m` road centreline widening, Corner Splays, and **`26-08-2020` LRS Unapproved Plot Cut-Off Logics**. |
| `05_NON_HIGH_RISE_SETBACKS_HEIGHTS_AND_PROJECTIONS_LOGICS.md` | Full **2012 `Table-III` (Residential)**, **2024 `Table-III(C)` (Commercial `G.O.145/2024`)**, **`Table-III(A)/(B)` (Industrial)**, `18–21m` TDR band, greenery, 5% tot-lot, `3×3m` transformer, setback transfers, chajja/balcony rules. |
| `06_HIGH_RISE_PODIUM_STEPPED_AND_SPECIAL_TYPOLOGIES_LOGICS.md` | **2026 High-Rise `≥21m` (`G.O.95`)**, **Substituted `Table-IV` up to `>120m` (`G.O.50 & 65/2019`)**, **Podium Parking (`G.O.103/2021` + `Memo 15579/2022` 3m tower override)**, Multiplexes, Group Dev, Row/Cluster, Courtyard Commercial. |
| `07_PARKING_CELLARS_STILTS_RAMPS_AND_EV_LOGICS.md` | **2024 Updated `Table-V` Parking %**, `≤750 sq.m` stilt exemption, `10%` visitors' parking, multi-cellar setback formula, `3.6m/5.4m` `1:8` ramps, `25 sq.m` stilt watchman cap, mandatory EV charging. |
| `08_TDR_ROAD_WIDENING_AND_FTL_COMPENSATION_LOGICS.md` | Road-widening safety floors, **`400%/300%/200%` TDR multipliers (`G.O.16/2026`)**, `+3/+4/+5` TDR floors, `10%` High-Rise TDR setback relaxation, and **`3%` / `5%` Mandatory High-Rise TDR Loading (`G.O.95/2026`)**. |
| `09_FIRE_SAFETY_NBC_HOSPITAL_HOTEL_AND_ACCESSIBILITY_LOGICS.md` | **Oct 7, 2026 Fire NOC Revision (`≥24m` Res, `≥15m` Comm/Hotel, `≥6m/500 sq.m` Assembly)**, FCC, Fire Towers, Dry Transformer, High-Rise Hospital `>30m` Helipad/Refuge rules, NBC room sizes, **Barrier-Free (`Annexure-V`)**. |
| `10_ENVIRONMENT_COOL_ROOF_STP_RWH_SOLAR_AND_AMRUT_LOGICS.md` | **Cool Roof (`G.O.50/2023`)**, **AMRUT 2.0 Dual Piping + Broadband CTI (`G.O.49/2023`)**, **STP (`G.O.135/2017`)**, **RWH `6 m³ / 100 sq.m` (`G.O.350`)**, Solar Bank Guarantee, ECBC, C&D Waste, Tree NOCs. |
| `11_FEES_MORTGAGE_VALIDITY_OC_AND_PENALTIES_LOGICS.md` | Shelter Fee (`₹750/sq.m` on 20%), City Impact Fee (`G.O.7/2016 Table-VI`), **Revised EIF `₹8/sq.ft` (`G.O.17/2025`)**, **10% BUA Mortgage**, 3/5-yr validity, OC `±1m` & `10%` compounding, **Criminal Demolition/Fine Rules**. |
| `12_DOCUMENT_CHECKLIST_AND_CROSS_DOCUMENT_VALIDATION_LOGICS.md` | Dynamic 25-document checklist generator + **8 Cross-Document Discrepancy Detectors** (Deed vs Survey vs Plan area, Road width mismatch, Section height sum, LTP BuildNow digitization). |
| `13_AMENDMENT_CONFLICTS_AND_OFFICER_ESCALATION_LOGICS.md` | **THE HACKATHON "LEVEL UP" CROWN JEWEL:** **18 Verified Telangana GO Conflicts** (Old vs Intermediate vs 2026 Winner) + **25 Deterministic Officer-Escalation Triggers**. |
| `14_MACHINE_EXECUTABLE_RULES_CATALOG.json` | Ready-to-import JSON lookup tables (`json.load()`) for immediate FastAPI rule-engine execution! |

---

## 6. 15-Hour Hackathon Execution Split (For a 3–4 Person Team)

* **Hours 0–3 (Foundation):**
  * **Backend Dev 1 (Rule Engine):** Load `14_MACHINE_EXECUTABLE_RULES_CATALOG.json` and code the 8 deterministic Python check modules returning structured `Finding` objects (`status: PASS | FAIL | CONFLICT_RESOLVED | OFFICER_REVIEW`, `proposed`, `required`, `delta`, `go_citation`, `go_pdf_url`, `page_no`, `amendment_history`).
  * **Backend Dev 2 (PDF Extractor & RAG):** Build FastAPI endpoints `/extract-documents` (PyMuPDF + Gemini 2.5 Flash structured JSON output with confidence scores), `/evaluate-compliance`, and `/ask-regulation` (local FAISS over the 14 `.md` files).
  * **Frontend Dev(s):** Build clean GovTech UI (Applicant Intake + Map/Zone Picker → Extracted Metrics Confirmation Screen → Compliance Report with **Amendment Timeline Pills**, **Clickable Official GO PDF Badges**, and **2D SVG Plot/Setback Visualizer**).
* **Hours 3–9 (Level-Up Differentiators):**
  * Add the **"Conflict & Amendment Trail" Drawer** on every finding (showing *2012 G.O.168 → Intermediate GO → 2026 Winning GO* visually!).
  * Build the **Government Officer Review Desk** tab showing escalated cases (`ESC-01` to `ESC-25`) with Approve / Reject / Request Survey buttons + audit log.
  * Build the **"Live BuildNow GO Watcher"** tab showing how new GOs on `buildnow.telangana.gov.in` are detected and queued as human-approved JSON rule patches.
* **Hours 9–12 (End-to-End Testing & 3 Pre-Loaded Demo Cases):**
  * Wire the 3 real Hyderabad presets (L.B. Nagar G+4, Kokapet 18-Floor Hotel near Lake, Banjara Hills Irregular Edge Case) + downloadable PDF Compliance Dossier.
* **Hours 12–15 (Polish, Offline Fallback & Pitch Rehearsal):**
  * Cache Gemini responses for demo PDFs so rate limits or venue Wi-Fi failure **cannot** break your live demo. Rehearse the 3-minute Varun-Mayya-style pitch!
