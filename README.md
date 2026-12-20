# NirmanSetu (నిర్మాణ సేతు)

**Telangana Pre-Submission Building Plan Compliance, GIS Spatial Intelligence & Autonomous e-Gazette Regulatory Platform**

Built by **Team TryHackUs** (*M. Karthik, R. Bhanu Prakash Reddy, V. Vinay Kumar* — Dept. of CSE (AI & ML), Sreenidhi Institute of Science and Technology) for **"Rejected Again: The Permit Puzzle"**.

---

## Live Deployed URLs

### 1. Vercel Production (Unified Full-Stack Vercel Services — Live Now)
| Surface | Live URL |
| :--- | :--- |
| **Official NirmanSetu Citizen Portal** | https://nirmansetu-telangana.vercel.app/ |
| **NirmanSetu Regulatory Lab (Phase 2 Console)** | https://nirmansetu-telangana.vercel.app/lab |
| **Telangana MA&UD Official e-Gazette Portal** | https://nirmansetu-telangana.vercel.app/gazette |
| **API Health & RAG Status** | https://nirmansetu-telangana.vercel.app/api/health |
| **Prometheus OpenMetrics Endpoint** | https://nirmansetu-telangana.vercel.app/metrics |

### 2. Render Multi-Service Blueprint URLs ([render.yaml](render.yaml))
| Service | Render URL |
| :--- | :--- |
| **Citizen Portal (Static Site)** | https://nirmansetu-portal.onrender.com |
| **Regulatory Lab (Static Site)** | https://nirmansetu-regulatory-lab.onrender.com |
| **Main Compliance, RAG & Lab API (Docker)** | https://nirmansetu-main-api.onrender.com |
| **Telangana MA&UD e-Gazette Portal (Docker)** | https://nirmansetu-telangana-egazette.onrender.com/gazette |

---

## Platform Capabilities

### 4 Citizen Online Services (GIGW 3.0 / Telangana State Portal Design)
1. **Pre-Submission Building Plan & Multi-PDF Verification (`/`)**
   - Ingests multi-page architectural, sale deed, survey, structural, and NOC PDFs via a **3-Layer Hybrid Extractor** (PyMuPDF coordinate/regex + line-level NOC isolation + Gemini schema normalizer with per-field provenance).
   - Evaluates **20+ deterministic statutory rule matrices** across **G.O.Ms.No. 168 (2012)** through **G.O.Ms.No. 95 (2026)**, **TGFD Circular Memo Rc.No. 3455/MSB/2026**, **G.O.Ms.No. 99 (HYDRAA)**, **CURE Zone reorganization** (GHMC, Cyberabad MC, Malkajgiri MC), **HMDA/DTCP**, and **AAI CCZM**.
   - Renders a **Real Esri Satellite, Street GIS & Interactive 3D Building Envelope Map** plotting 4-corner DGPS coordinates, road-widening strips, required setback envelopes, and building footprints.
   - Routes uncodified edge cases to the **Town Planning Officer Escalation Desk** instead of guessing, and opens a **project-isolated Grounded RAG AI Helpdesk** (186 indexed statutory chunks using zero-dependency pure-Python TF-IDF + Gemini).
2. **Daily Construction, G.O. & Civic Rules Short News Feed (`/`)**
   - Way2News-style **60–100 word daily news cards** with Previous/Next flipping, category filters, and automatic live injection of newly scraped Extraordinary e-Gazette orders.
3. **Telangana District & CURE Municipality GIS Map**
   - Interactive Telangana state district map that reveals color-coded **GHMC Core**, **Cyberabad MC**, **Malkajgiri MC**, **HMDA**, and blue **HYDRAA Lake FTL buffer** zones on zoom with a right-side Rules Inspector.
4. **Local Site Constraints Map (L.B. Nagar, Gachibowli, Madhapur & Live GPS)**
   - Pre-purchase constraint explorer highlighting blue **Water Bodies**, red **Highways/Arterial Roads**, and amber **Commercial Malls** with exact no-construction limits, RoW surrender, and Traffic/Metro NOC rules in the right sidebar.

### Additional Portal Features
- **18 Telangana Government Departments Directory:** Mega-menu and dedicated internal pages detailing each department's mandate, NOC role, and recent G.O. amendments.
- **GIGW 3.0 Civic Chrome:** Frozen sticky header, bilingual (`English` / `తెలుగు`) toggle, floating right-edge Universal Accessibility widget (`A-/A/A+`, High Contrast, Link Highlight), translucent sliding hero carousel, scrolling Live Updates marquee, scrollable Latest Notifications panel, and horizontal Government Boards logo scroller.
- **Phase 2 Autonomous e-Gazette Scraper & Regulatory Lab (`/lab` + `/gazette`):** Guardrailed 18-parameter statutory policy editor that publishes signed `G.O.Ms.No.` PDFs to the e-Gazette portal, triggers the 2-Layer (PyMuPDF + Gemini) web scraper, hot-updates active JSON rule cards, and supports 1-click reset.

---

## Multi-Key Gemini Failover & Shared SQLite WAL

Configure one `GEMINI_API_KEY` environment variable containing one or more comma-separated keys:

```env
GEMINI_API_KEY=your_primary_key,your_backup_key,your_tertiary_key
```

If the primary key hits `429` (quota) or `401/403` (auth error), `backend/gemini_client.py` automatically fails over to the backup key and exports Prometheus + Loki telemetry (`key_slot`, `model`, `latency_ms`, `status`, `failover_used`) without ever logging secret values.

---

## Run Locally

### Option A — Full Stack + Observability via Docker Compose
```bash
docker compose up --build
```
- **Citizen Portal:** http://localhost:5173
- **Regulatory Lab:** http://localhost:5174
- **Telangana e-Gazette:** http://localhost:8001/gazette
- **Grafana AI & API Dashboard:** http://localhost:3000 (`admin` / `nirmansetu2026`)
- **Prometheus Targets:** http://localhost:9090/targets
- **Loki Readiness:** http://localhost:3100/ready

### Option B — Direct Dev Servers (Python + Vite)
```bash
# Terminal 1: Main FastAPI API (8000)
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

# Terminal 2: Telangana e-Gazette Portal (8001)
python -m uvicorn backend.gov_gazette_portal:gov_app --host 127.0.0.1 --port 8001

# Terminal 3: Citizen Portal (5173)
cd frontend && npm run dev

# Terminal 4: Regulatory Lab (5174)
cd frontend && npm run dev:lab
```

---

## Deployment & DevOps Architecture

- **Vercel Services ([vercel.json](vercel.json)):** Deploys `frontend` (Vite multi-page `index.html` + `lab.html`) and `backend` (FastAPI ASGI via [api/index.py](api/index.py)) atomically in one project with `/tmp` serverless SQLite storage.
- **Render Blueprints ([render.yaml](render.yaml) & [render.observability.yaml](render.observability.yaml)):** Deploys the 2 Dockerized FastAPI backends (`Dockerfile.api`, `Dockerfile.gazette`), 2 Vite static sites, and optional Prometheus + Grafana + Loki stack.
- **Infrastructure & CI/CD:** Terraform ([devops/terraform/](devops/terraform/)), Kubernetes ([devops/k8s/nirmansetu-stack.yaml](devops/k8s/nirmansetu-stack.yaml)), CI lint/test/build ([.github/workflows/ci-cd.yml](.github/workflows/ci-cd.yml)), and scheduled 6-hour e-Gazette crawler ([.github/workflows/gazette-crawler.yml](.github/workflows/gazette-crawler.yml)).

---

## Multi-PDF Verification Test Suites

- **Phase 1 Bundles (`test_inputs/input_01` – `input_10`):** 10 realistic Hyderabad scenarios (5 authentic 8-page municipal PDFs per folder with WGS84 GPS coordinates).
- **Phase 2 Gazette Amendment Bundles (`phase2_test_inputs/p2_case_01` – `p2_case_04`):** 4 Before-PASS → After-FAIL Gazette simulation scenarios.
- **Run Automated Verification:**
  ```bash
  python backend/tests/test_gemini_failover_and_db.py
  python backend/tests/test_all_cases.py
  ```
