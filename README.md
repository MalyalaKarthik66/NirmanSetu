# NirmanSetu (నిర్మాణ సేతు)

NirmanSetu is a student demonstration of building-plan pre-scrutiny, GIS and simulated Gazette publishing for Hyderabad and Telangana. Team TryHackUs built it at Sreenidhi Institute of Science and Technology. Use the provided sample cases and documents for demonstrations.

## How the three sites fit together

| Site | Entry point | Responsibility |
| --- | --- | --- |
| Citizen Portal | React/Vite, local port 5173 | Uploads plans, shows findings and PDF dossiers, and provides GIS maps, a reference-grounded helpdesk and a news feed. |
| Regulatory Lab | React/Vite, local port 5174 | Shows the current rule matrix and lets the demo operator stage an amendment, publish it, sync the Gazette and reset the demo. |
| e-Gazette | FastAPI, local port 8001 at `/gazette` | Owns the demo order registry and generates downloadable PDFs with simulated-order labels. |
| Shared application API | FastAPI, local port 8000 | Owns reports and the active rule snapshot. It serves both React sites and communicates with the Gazette over HTTP. |

1. The Citizen Portal submits PDFs to `/api/extract`. PyMuPDF reads native text, Gemini can supplement extraction, and structured fields include source information. The user reviews the extracted draft before running the audit.
2. `/api/evaluate` runs the deterministic rule engine against the current rule snapshot. It produces the verdict, citations, escalation findings and report. Gemini is used for optional narrative and helpdesk responses. The helpdesk retrieves relevant knowledge-base excerpts and can return a citation-based fallback.
3. The Lab calls `/api/lab/publish-and-sync`. The API sends the simulated amendment to the Gazette, reads the published HTML register and PDFs, and compiles the rule overlay. It applies orders oldest to newest, refreshes the RAG index and exposes new amendments through the Citizen Portal's news API.
4. The next Citizen Portal audit reads the new thresholds. The Lab can reset the Gazette and discard the active overlay to rerun the baseline. Each service owns its SQLite tables. On Render their files live in separate service filesystems.

## Run locally

```bash
docker compose up --build
```

- [Citizen Portal](http://localhost:5173)
- [Regulatory Lab](http://localhost:5174)
- [e-Gazette](http://localhost:8001/gazette)
- [Grafana](http://localhost:3000/d/nirmansetu-ai-api-exec) with user `admin` and the local `GRAFANA_ADMIN_PASSWORD` override (Compose defaults to `nirmansetu2026`).
- [Prometheus targets](http://localhost:9090/targets) and [Loki readiness](http://localhost:3100/ready).

Set `GEMINI_API_KEY` in the root `.env` or the main API's Render environment. It accepts an ordered, comma-separated list of primary and backup keys. The app records model, operation, outcome, latency and logical key slot. Logs and metrics exclude credential values and document contents.

## Deploy on Render

Use the repository's [application Blueprint](render.yaml) for the three sites and the shared API. The React builds consume the API and Gazette URLs as build-time variables. If Render assigns a different site hostname, update `VITE_LAB_URL` on the Citizen Portal and `VITE_PORTAL_URL` on the Regulatory Lab, then rebuild. The Blueprint generates a server-to-server Gazette write key and an operator key for the Lab and Officer Desk. Enter the operator key at presentation time. The optional GitHub crawler needs `NIRMANSETU_API_URL` and the corresponding `NIRMANSETU_OPERATOR_KEY` GitHub secrets.

The base Blueprint uses Render's Free plan. A cold service can take about a minute to start. Free instances lose runtime files after a restart or redeploy. For durable reports and demo orders, attach a persistent disk at `/data` on **each** of the two backend services and keep that directory configured as `NIRMANSETU_DATA_DIR`. [Render Free plan](https://render.com/docs/free) · [Persistent disks](https://render.com/docs/disks)

The optional [observability Blueprint](render.observability.yaml) uses three paid services in the same region and workspace. It provisions a password-protected Grafana dashboard and keeps Prometheus and Loki on Render's private network. After creating the Blueprint, set `NIRMANSETU_LOKI_HOSTPORT` on the API and Gazette to the private Loki hostname and port shown by Render. Read the Grafana admin password from its service environment. The observability containers in this Blueprint keep ephemeral history. Continuous Prometheus scraping can use up the free application services' monthly instance hours. [Render pricing](https://render.com/pricing) · [Private networking](https://render.com/docs/private-network)

## Presentation walkthrough

1. In Grafana, open **NirmanSetu Operations** and check that Prometheus can reach both backend services.
2. In the Lab, connect and scrape. In the Citizen Portal, use a Phase 2 sample case to establish the baseline verdict.
3. Stage the corresponding scenario in the Lab and select **Publish Demo Order & Sync Gazette**. Open its PDF in the e-Gazette, check the matching story in the Citizen Portal, and rerun the same case to see the amended verdict and its citation.
4. In Grafana, match the publish and sync events in Loki. Use the Gemini timeline to explain which operation called the model, which key slot it used and whether it succeeded. The charts label token counts as estimates. Quota and key failovers appear when the provider actually returns those outcomes.
