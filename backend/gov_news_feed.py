"""
Way2News-style Short Civic, Construction & Telangana Government Regulatory News Feed (60–100 words per card).
Automatically prepends any newly published Extraordinary G.O. scraped from the Telangana MA&UD e-Gazette Portal.
"""

from typing import Any, Dict, List
from .gazette_scraper import load_gazette_state

CURATED_TELANGANA_CIVIC_NEWS: List[Dict[str, Any]] = [
    {
        "id": "NEWS-TG-2026-01",
        "category": "Building Rules & G.O.s",
        "headline": "G.O.Ms.No. 95 Overhauls High-Rise Mandatory TDR & Setback Norms Across Hyderabad",
        "summary": (
            "The Municipal Administration and Urban Development (MA&UD) Department issued G.O.Ms.No. 95 introducing mandatory "
            "Transferable Development Rights (TDR) utilization slabs for high-rise constructions exceeding ten floors across "
            "GHMC and HMDA limits. Builders proposing 11 to 20 floors must now source 10 percent of incremental built-up area "
            "through digital TDR certificates, with half submitted prior to building permit sanction and the remainder before "
            "Occupancy Certificate release. The reform accelerates road-widening land acquisition without cash compensation delays while "
            "standardizing podium and tower step-back geometry across all urban development corridors."
        ),
        "department": "MA&UD Department",
        "go_ref": "G.O.Ms.No. 95, MA&UD (Plg.III)",
        "published_date": "18 Dec 2026",
        "location_tag": "Hyderabad Metropolitan Region",
        "image_url": "/gov/hyderabad_urban_corridor.jpg",
        "impact_takeaway": "High-rises above 10 floors must attach 50% of required TDR certificates at permit stage.",
        "is_breaking": True,
    },
    {
        "id": "NEWS-TG-2026-02",
        "category": "Fire & Aviation NOCs",
        "headline": "Telangana Fire Department Clarifies Residential 15m vs Commercial 18m Fire NOC Triggers",
        "summary": (
            "Through Circular Memo Rc.No. 3455/MSB/2026, the Telangana Fire, Disaster Response and Civil Defence Department "
            "resolved long-standing ambiguity between G.O.Ms.No. 168 and the Telangana Fire Service Act regarding Multi-Storeyed "
            "Building clearances. Residential apartment complexes exceeding 15 meters in height—excluding stilt parking up to "
            "2.75 meters—and commercial or institutional buildings above 18 meters must obtain Provisional Fire NOC prior to "
            "sanction. Additionally, a minimum six-meter clear fire-tender driveway and twelve-meter turning radius are strictly "
            "audited during digital pre-scrutiny before forwarding files to zonal town planning officers."
        ),
        "department": "Telangana Fire & Disaster Response (TGFD)",
        "go_ref": "Circular Memo Rc.No. 3455/MSB/2026",
        "published_date": "17 Dec 2026",
        "location_tag": "Statewide ULBs & Corporations",
        "image_url": "/gov/hitec_city_skyline.jpg",
        "impact_takeaway": "Residential buildings >15m height (excl. stilt) require Provisional Fire NOC before plan approval.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-03",
        "category": "HYDRAA & Water Bodies",
        "headline": "HYDRAA Enforces Zero-Construction Buffer Zones Around Notified Lakes and Master Plan Nalas",
        "summary": (
            "The Hyderabad Disaster Response and Asset Protection Agency (HYDRAA), empowered under G.O.Ms.No. 99, has integrated "
            "Full Tank Level (FTL) and buffer-zone geofencing directly into urban building permission workflows. Plots abutting "
            "lakes spanning 10 hectares or larger must maintain a strict 30-meter no-development buffer beyond the certified FTL "
            "boundary, while major storm-water nalas require a nine-meter buffer strip. Any application falling near preliminary "
            "or disputed water-body notifications is automatically routed for joint Irrigation and Revenue field verification "
            "instead of automated self-certification approval."
        ),
        "department": "HYDRAA & Irrigation Department",
        "go_ref": "G.O.Ms.No. 99, MA&UD",
        "published_date": "16 Dec 2026",
        "location_tag": "ORR Core Urban Region (CURE)",
        "image_url": "/gov/hitec_city_skyline.jpg",
        "impact_takeaway": "30m FTL buffer for lakes ≥10 Ha and joint Revenue-Irrigation NOC are mandatory prior to filing.",
        "is_breaking": True,
    },
    {
        "id": "NEWS-TG-2026-04",
        "category": "Municipal & CURE Zone",
        "headline": "CURE Reorganization Routes Building Permits Across GHMC, Cyberabad & Malkajgiri Corporations",
        "summary": (
            "Under the Core Urban Region (CURE) governance reorganization inside the Outer Ring Road, municipal building plan "
            "scrutiny is now streamlined across three dedicated corporations: Greater Hyderabad (GHMC), Cyberabad Municipal "
            "Corporation (covering Serilingampally, Madhapur, Gachibowli, Kondapur, and Kukatpally), and Malkajgiri Municipal "
            "Corporation (covering Uppal, LB Nagar, Kompally, and Medchal corridors). Applicants submitting architectural plans "
            "are automatically mapped to their respective Corporation Town Planning wing based on mandal and revenue village, "
            "cutting file transfer delays between erstwhile municipalities and metropolitan circles by nearly forty percent."
        ),
        "department": "MA&UD & CURE Municipal Corporations",
        "go_ref": "G.O.Ms.No. 55 & G.O.Ms.No. 264, MA&UD",
        "published_date": "15 Dec 2026",
        "location_tag": "GHMC • Cyberabad • Malkajgiri",
        "image_url": "/gov/charminar_hyderabad.jpg",
        "impact_takeaway": "Mandal-based routing directs western IT corridor permits to Cyberabad Municipal Corporation.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-05",
        "category": "Building Rules & G.O.s",
        "headline": "BuildNow AI Single-Window Delivers Instant Registration for Residential Plots Up to 200 Sq.m",
        "summary": (
            "Telangana's upgraded BuildNow digital approval framework continues fast-track citizen clearances for individual "
            "residential homeowners. Plots measuring up to 75 square yards (63 sq.m) with Ground plus One floor qualify for "
            "token one-rupee registration, while plots up to 200 square meters and heights up to 10 meters receive instant "
            "online registration upon uploading sale deeds and standard setback declarations. Mid-sized residential plots between "
            "200 and 500 square meters up to 10 meters height qualify for Instant Self-Certification without pre-inspection "
            "waiting periods, subject to post-verification audit."
        ),
        "department": "BuildNow / TG-bPASS Directorate",
        "go_ref": "Telangana Municipalities Act, 2019 — Sec. 174",
        "published_date": "14 Dec 2026",
        "location_tag": "All Telangana Municipalities",
        "image_url": "/gov/hyderabad_urban_corridor.jpg",
        "impact_takeaway": "Plots ≤200 sq.m and ≤10m height get Instant Online Registration without manual scrutiny queues.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-06",
        "category": "Green & Sustainability",
        "headline": "Mandatory Rooftop Solar PV and Dedicated EV Charging Bays Linked to Occupancy Certificates",
        "summary": (
            "To advance Telangana's clean urban energy targets, MA&UD and TGREDCO have mandated grid-connected rooftop solar "
            "photovoltaic installations across all new residential apartment and commercial developments on plots of 500 square "
            "meters and above, requiring at least 5.0 kWp capacity per 1,000 square meters of built-up area. Concurrently, "
            "projects exceeding 1,500 square meters of built-up area must earmark at least five percent of total parking bays "
            "with dedicated EV charging conduits and load provisioning, verified jointly before Occupancy Certificate issuance."
        ),
        "department": "MA&UD & Energy Department (TGREDCO)",
        "go_ref": "G.O.Ms.No. 101 & 102, MA&UD",
        "published_date": "13 Dec 2026",
        "location_tag": "GHMC, HMDA & All ULBs",
        "image_url": "/gov/hyderabad_urban_corridor.jpg",
        "impact_takeaway": "Provide ≥5.0 kWp/1000 sq.m rooftop solar and ≥5% EV-ready parking bays in architectural schedules.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-07",
        "category": "Land, RERA & Registration",
        "headline": "Bhu Bharati & IGRS Encumbrance Verification Integrated with Building Plan Ownership Checks",
        "summary": (
            "The Revenue and Registration & Stamps (IGRS) departments have linked Bhu Bharati survey extracts and thirteen-year "
            "Encumbrance Certificates directly with municipal pre-scrutiny checks. Before an architectural drawing is accepted "
            "for single-window evaluation, automated cross-document validation compares the registered sale deed plot area, "
            "survey number, and link-document chain against Prohibited Property lists under Section 22-A of the Registration Act. "
            "Any discrepancy exceeding five percent between deed area and physically surveyed site dimensions triggers mandatory "
            "clarification before fee challan generation."
        ),
        "department": "Revenue (Bhu Bharati) & IGRS Telangana",
        "go_ref": "IGRS & MA&UD Data-Sharing Circular 2026",
        "published_date": "12 Dec 2026",
        "location_tag": "Telangana State",
        "image_url": "/gov/kakatiya_arch.jpg",
        "impact_takeaway": "Ensure Sale Deed area, EC survey number, and architectural site plan match within tolerance.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-08",
        "category": "Green & Sustainability",
        "headline": "Telangana Cool Roof Policy Mandates High-SRI Roof Coatings to Combat Urban Heat Islands",
        "summary": (
            "With summer peak temperatures rising across urban Hyderabad, the Telangana Cool Roof Policy enforces mandatory "
            "heat-reflective roofing across all government, commercial, institutional, and multi-family residential buildings on "
            "plots measuring 600 square yards (500 sq.m) and above. Architects must specify cool roof tiles or coatings achieving "
            "a minimum Solar Reflectance Index (SRI) of 78 on the terrace plan, alongside rainwater harvesting recharge pits "
            "sized proportionate to rooftop catchment area, before final Occupancy Certificate sign-off by municipal inspectors."
        ),
        "department": "MA&UD Town Planning Wing",
        "go_ref": "Telangana Cool Roof Policy Notification",
        "published_date": "11 Dec 2026",
        "location_tag": "Hyderabad & Municipal Towns",
        "image_url": "/gov/charminar_hyderabad.jpg",
        "impact_takeaway": "Specify Cool Roof SRI ≥ 78 and Rainwater Harvesting pit volume on terrace drawings.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-09",
        "category": "Land, RERA & Registration",
        "headline": "TG-RERA Mandates Sanctions & 10% Municipal Mortgage Disclosure Before Project Marketing",
        "summary": (
            "The Telangana Real Estate Regulatory Authority (TG-RERA) issued an enforcement advisory reminding developers that "
            "no residential layout or apartment project exceeding 500 square meters or eight dwelling units may be advertised "
            "without displaying a valid municipal building permit number and registered 10 percent mortgage deed details. Under "
            "G.O.Ms.No. 168 Rule 25, ten percent of habitable built-up area remains mortgaged to the sanctioning authority and "
            "is released strictly upon verifying zero unauthorized deviations during Occupancy Certificate inspection."
        ),
        "department": "TG-RERA (Real Estate Regulatory Authority)",
        "go_ref": "RERA Act Sec. 3 & G.O.Ms.No. 168 Rule 25",
        "published_date": "10 Dec 2026",
        "location_tag": "Telangana State",
        "image_url": "/gov/hyderabad_urban_corridor.jpg",
        "impact_takeaway": "Projects >500 sq.m or >8 units require approved building permit + 10% mortgage registration.",
        "is_breaking": False,
    },
    {
        "id": "NEWS-TG-2026-10",
        "category": "Fire & Aviation NOCs",
        "headline": "AAI Colour-Coded Zoning Maps Simplify Height Clearances Near Shamshabad & Begumpet Funnels",
        "summary": (
            "The Airports Authority of India (AAI) and HMDA reminded builders in Shamshabad, Rajendranagar, Gachibowli, Begumpet, "
            "and Bowenpally corridors to verify permissible top elevation in Above Mean Sea Level (AMSL) meters against official "
            "Colour-Coded Zoning Maps (CCZM). Whenever a proposed building's physical height plus site ground elevation exceeds "
            "the grid's CCZM ceiling—or sits within 20 kilometers of an active aerodrome funnel—an online NOCAS Aviation NOC must "
            "be enclosed prior to high-rise structural scrutiny."
        ),
        "department": "Airports Authority of India & HMDA",
        "go_ref": "GSR 751(E) Aviation Height Rules & G.O.168",
        "published_date": "09 Dec 2026",
        "location_tag": "RGIA Shamshabad & Begumpet Zones",
        "image_url": "/gov/hitec_city_skyline.jpg",
        "impact_takeaway": "Check site AMSL + building height against CCZM caps before finalizing high-rise floor counts.",
        "is_breaking": False,
    },
]


def _word_count(text: str) -> int:
    return len([w for w in text.split() if w.strip()])


def get_civic_news_feed(category: str = "ALL") -> Dict[str, Any]:
    items: List[Dict[str, Any]] = []

    # Prepend live scraped Extraordinary Gazette G.O.s when Phase 2 Gazette connection is active!
    g_state = load_gazette_state()
    if g_state.get("connected"):
        for idx, order in enumerate(g_state.get("scraped_orders", [])):
            if order.get("is_baseline"):
                continue
            amends = order.get("amendments", [])
            clause_bits = "; ".join(
                f"{a.get('parameter_label', a.get('param_key'))} updated from {a.get('previous_value')}{a.get('unit','')} "
                f"to {a.get('amended_value')}{a.get('unit','')}"
                for a in amends[:3]
            )
            summary = (
                f"In an Extraordinary Telangana State e-Gazette notification ({order.get('go_number')} dated {order.get('issue_date')}), "
                f"the Municipal Administration and Urban Development Department notified immediate statutory amendments to "
                f"Development Control Regulations: {clause_bits}. NirmanSetu's autonomous 2-Layer Gazette compiler has verified "
                f"the digitally signed Government Order PDF and hot-updated active pre-submission compliance rule cards across "
                f"GHMC, Cyberabad, Malkajgiri, and HMDA sanctioning authorities effective immediately for all new building plan applications."
            )
            items.append({
                "id": f"NEWS-LIVE-GAZ-{idx + 1}",
                "category": "Building Rules & G.O.s",
                "headline": f"[LIVE e-GAZETTE] {order.get('go_number')}: {order.get('subject_title', 'Statutory Building Rules Amendment')}",
                "summary": summary,
                "word_count": _word_count(summary),
                "department": "MA&UD e-Gazette Extraordinary Notification",
                "go_ref": f"{order.get('go_number')} dt. {order.get('issue_date')}",
                "pdf_url": order.get("pdf_url"),
                "published_date": order.get("issue_date", "Today"),
                "location_tag": "Statewide — Immediate Effect",
                "image_url": "/gov/hyderabad_urban_corridor.jpg",
                "impact_takeaway": f"Active pre-scrutiny thresholds updated live via {order.get('go_number')}.",
                "is_breaking": True,
                "is_live_gazette": True,
            })

    for story in CURATED_TELANGANA_CIVIC_NEWS:
        enriched = dict(story)
        enriched["word_count"] = _word_count(story["summary"])
        enriched["is_live_gazette"] = False
        items.append(enriched)

    if category and category.upper() != "ALL":
        filtered = [x for x in items if x["category"].lower() == category.lower()]
    else:
        filtered = items

    categories = [
        "ALL",
        "Building Rules & G.O.s",
        "Municipal & CURE Zone",
        "HYDRAA & Water Bodies",
        "Fire & Aviation NOCs",
        "Green & Sustainability",
        "Land, RERA & Registration",
    ]
    return {
        "total": len(filtered),
        "categories": categories,
        "items": filtered,
    }
