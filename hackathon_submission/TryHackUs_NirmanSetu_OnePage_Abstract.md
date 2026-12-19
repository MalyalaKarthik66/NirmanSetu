# NirmanSetu (నిర్మాణ సేతు) — Pre-Submission Building Plan Compliance & Live e-Gazette Regulatory Intelligence
**Team Name:** `TryHackUs`  |  **Problem Track:** *Rejected Again: The Permit Puzzle*  
**Institution:** Sreenidhi Institute of Science and Technology (SNIST) — Dept. of CSE (AI & ML)

## 1. Team Details
| Team Member Name | Roll Number | College Email Address | Contact Number |
| :--- | :--- | :--- | :--- |
| **M. Karthik** | `24311A66Q9` | 24311A66Q9@aiml.sreenidhi.edu.in | `+91 [Fill Contact No.]` |
| **R. Bhanu Prakash Reddy** | `24311A66M4` | 24311A66M4@aiml.sreenidhi.edu.in | `+91 [Fill Contact No.]` |
| **V. Vinay Kumar** | `25315A6631` | 25315A6631@aiml.sreenidhi.edu.in | `+91 [Fill Contact No.]` |

## 2. Problem Statement
Urban building regulations across Hyderabad and Telangana are fragmented across dozens of overlapping statutory documents, amendments, and circulars—including G.O.Ms.No. 168 (2012), G.O.Ms.No. 95 (2026), TGFD Fire Circular Memo Rc.No. 3455/MSB/2026, G.O.Ms.No. 99 (HYDRAA Lake/FTL & Nala buffers), CURE Zone jurisdiction orders (GHMC, Cyberabad & Malkajgiri Corporations), and Airport (AAI) elevation funnels. Because newer Government Orders partially supersede older tables, citizens, architects, and builders suffer repeated sequential rejections—fixing one issue only to be rejected weeks later for an overlooked setback, mandatory TDR slab, parking deficit, or missing NOC. Meanwhile, generic LLM compliance tools hallucinate numerical thresholds and guess dangerously on uncodified edge cases.

## 3. Proposed Approach & Complete System Architecture
NirmanSetu replaces multi-round municipal permit rejections with a single, deterministic, citation-backed pre-submission audit before an applicant files on TG-bPASS / BuildNow—combining a zero-hallucination statutory rule engine, visual 2D setback blueprint diagnostics, grounded RAG explainability, and autonomous Telangana e-Gazette rule synchronization:

- **1. 3-Layer Hybrid Multi-PDF Input Extractor:** Ingests real 5-document submission bundles (Sale Deed, Survey & Master Plan Land-Use Extract, Architectural Area/Setback Schedule, Structural Stability Certificate, and NOC Declarations) via Layer-1 PyMuPDF coordinate/regex parsing, Layer-2 line-level table & NOC status isolation, and Layer-3 Gemini schema normalization with field provenance.
- **2. Supersession-Aware Deterministic Rule-Card Engine & 2D Blueprint Visualizer:** Evaluates 20+ statutory rule matrices in one pass—BuildNow pathway routing (Instant Registration vs. Self-Certification vs. Single-Window), Master Plan road-widening & net-plot deduction, G.O.168/G.O.95 setbacks (rendered on an interactive 2D SVG Plot & Setback Map), mandatory TDR floor bands, parking/stilt norms, 10% mortgage & statutory fee estimation, Lake FTL/Nala buffers, and Fire/AAI NOCs—always applying the latest superseding G.O.
- **3. Town Planning Officer Escalation Desk (Zero Guessing on Anomalies):** Whenever an application triggers an uncodified conflict (e.g., mismatched Revenue vs. Master Plan land use, heritage or defence buffer overlap, or irregular plot geometry outside statutory tables), NirmanSetu refuses to guess and automatically compiles a structured Statutory Escalation Dossier for a human Town Planning Officer.
- **4. Session-Isolated Grounded RAG Regulatory AI Assistant:** Every verification run opens an isolated, project-scoped RAG assistant grounded strictly on the active compliance audit and indexed Telangana G.O. corpus—explaining why any clause failed in plain language with exact G.O. citations and fixes.
- **5. Autonomous Live e-Gazette Web Scraper & 2-Layer AI Rule Compiler:** Continuously scrapes official MA&UD e-Gazette notifications, downloads newly published G.O.Ms.No. PDFs, compiles amended thresholds (such as Rooftop Solar PV kWp mandates, EV Charging Bay %, and revised Fire/Setback triggers) via a 2-Layer PyMuPDF + Gemini extractor, hot-reloads active JSON rule cards, and tags affected checks as 'Recently Updated via e-Gazette'.

## 4. Upcoming Addition — Way2News-Style Civic, Construction & Government Rules News Feed:
We are shortly adding an integrated, Way2News-inspired short-format ('60-word crisp card') Regulatory & Construction News Feed inside NirmanSetu. Citizens, architects, and builders receive instant, vernacular-friendly (English & Telugu) digest cards on newly issued Telangana Government Orders, GHMC/HMDA/HYDRAA enforcement circulars, TDR & Lake FTL updates, municipal fee revisions, and local infrastructure alerts—filtered by zone and linked directly to the official Gazette PDF.

## 5. Validation, Tech Stack & Measurable Civic Impact
Verified across 14 end-to-end Hyderabad multi-PDF submission bundles (10 Phase-1 + 4 Phase-2 live Gazette amendment scenarios). Built with FastAPI, Python Deterministic JSON Rule-Card Engine, PyMuPDF, Google Gemini API (3-Layer PDF Extraction, Session-Isolated Grounded RAG & 2-Layer Gazette Compiler), and React + TypeScript + Tailwind Civic UI—cutting 3–5 rounds of avoidable rejections down to one transparent, citizen-friendly pre-submission check.
