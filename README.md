# NirmanSetu (నిర్మాణ సేతు)

**Hyderabad & Telangana Pre-Submission Building Plan Compliance, GIS Spatial Intelligence & Live e-Gazette Platform**  
*Built by Team **TryHackUs** — Sreenidhi Institute of Science and Technology (SNIST), Dept. of CSE (AI & ML)*

---

## Live Architecture (3 Interlinked Web Portals + Shared SQLite WAL + Observability)

1. **Official NirmanSetu Citizen Government Portal** (`Dockerfile.web`, local `:5173`)
   - Telangana GIGW 3.0 header, bilingual toggle (`English` / `తెలుగు`), accessibility tools (`A-/A/A+`, contrast, link highlight), translucent sliding hero carousel, live updates marquee, right-side scrollable notifications panel, 18-department directory, horizontal government board logo scroller, and 4-column Telangana portal footer.
   - **4 Citizen Services:**
     1. **Pre-Submission Building Plan Verification** (8-page municipal PDFs, 3-layer extraction, Esri Satellite + Street GIS + 3D Envelope setback viewer).
     2. **Daily Construction, G.O. & Civic Rules News Feed** (Way2News-style 60–100 word daily cards with Previous/Next & live Gazette sync).
     3. **Telangana District & CURE Municipality GIS Map** (district borders, zoom-aware GHMC / Cyberabad / Malkajgiri / HMDA divisions, blue lake FTL buffers).
     4. **Local Site Constraints Map (GPS)** (L.B. Nagar, Gachibowli, Madhapur + device GPS showing water bodies, highways & malls with right-sidebar rules).
2. **NirmanSetu Regulatory Lab** (`Dockerfile.lab`, local `:5174`)
   - Standalone Phase-2 policy editor & scraper console with 18 guardrailed statutory matrix parameters and 1-click official G.O. publishing + 2-Layer scraping into NirmanSetu.
3. **Telangana MA&UD Official e-Gazette Portal** (`Dockerfile.gazette`, local `:8001/gazette`)
   - Serves signed `G.O.Ms.No.` PDFs scraped autonomously by NirmanSetu's 2-Layer (PyMuPDF + Gemini) compiler.
4. **Main FastAPI Engine & Shared SQLite WAL DB** (`Dockerfile.api`, local `:8000`)
   - Exposes `/api/health`, `/api/evaluate`, `/api/extract`, `/api/news`, `/api/chat`, `/api/metrics/summary`, and **`/metrics` (Prometheus)**.

## Comma-Separated Multi-Key Gemini Failover

Configure **one** variable in `.env` (or Render Dashboard) with one or more comma-separated keys:

```env
GEMINI_API_KEY=your_primary_key,your_backup_key,your_tertiary_key
```

If the primary key returns `429` (quota exhausted) or `401/403` (invalid/revoked), `backend/gemini_client.py` automatically fails over to the next key and logs telemetry to Prometheus & Loki without ever logging secret values.

## One-Command Local Stack (Docker Compose + Observability)

```bash
docker compose up --build
```

- **Official Portal:** `http://localhost:5173`
- **Regulatory Lab:** `http://localhost:5174`
- **Telangana e-Gazette:** `http://localhost:8001/gazette`
- **Prometheus:** `http://localhost:9090`
- **Grafana Executive AI & API Dashboard:** `http://localhost:3000` (`admin` / `nirmansetu2026`)
- **Loki Log Store:** `http://localhost:3100`

## Cloud Deployment (Render + Vercel Ready)

- **Render Blueprint:** Connect this GitHub repo in Render → **New → Blueprint** (`render.yaml` deploys all 4 services automatically).
- **Vercel Frontend:** Import the repo directly in Vercel (`vercel.json` builds `frontend/` and proxies `/api/*` cleanly).
- **GitHub Actions:** `.github/workflows/ci-cd.yml` runs Python syntax checks, multi-key failover tests, deterministic rule tests, TypeScript strict check (`tsc --noEmit`), and Vite builds. `.github/workflows/gazette-crawler.yml` runs every 6 hours to trigger live e-Gazette syncs.
