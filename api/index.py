"""
Vercel Native Python ASGI Entrypoint for NirmanSetu.
Unifies the Main Compliance / RAG / News / Lab API (`backend.main:app`)
and the Telangana MA&UD Official e-Gazette Portal (`backend.gov_gazette_portal:gov_app`)
under a single zero-dependency serverless FastAPI deployment.
"""

from backend.gov_gazette_portal import (
    api_list_orders,
    api_publish_order,
    api_reset_portal,
    render_official_gov_portal,
    serve_gazette_pdf,
)
from backend.main import app

# Mount Telangana e-Gazette HTML, PDF, and REST endpoints on the unified Vercel ASGI app
app.add_api_route("/gazette", render_official_gov_portal, methods=["GET"], include_in_schema=False)
app.add_api_route("/gazette/pdfs/{filename}", serve_gazette_pdf, methods=["GET"], include_in_schema=False)
app.add_api_route("/api/gov/orders", api_list_orders, methods=["GET"])
app.add_api_route("/api/gov/publish", api_publish_order, methods=["POST"])
app.add_api_route("/api/gov/reset", api_reset_portal, methods=["POST"])
