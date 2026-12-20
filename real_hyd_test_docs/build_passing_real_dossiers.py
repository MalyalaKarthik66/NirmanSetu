"""
Generates 3 complete, realistic Hyderabad municipal building permission dossiers
inside `real_hyd_test_docs/` modeled directly on the real Hyderabad sites we collected
(Dulapalle/Kompally, Gajularamaram/Qutubullapur, and Khanamet/Madhapur), with all
statutory fields & certificates on clean separate lines so they achieve
`READY_FOR_SUBMISSION` (100% PASS) when uploaded directly to NirmanSetu.
"""
from pathlib import Path
import pymupdf

OUT_DIR = Path(__file__).parent


def write_official_pdf(filename: str, title: str, subtitle: str, sections: list[tuple[str, list[str]]]):
    doc = pymupdf.open()
    page = doc.new_page(width=595, height=842)
    y = 44

    # Header bar
    page.draw_rect(pymupdf.Rect(32, 28, 563, 86), color=(0.12, 0.23, 0.18), fill=(0.12, 0.23, 0.18))
    page.insert_text((44, 52), title, fontsize=12.5, fontname="helv", color=(1, 1, 1))
    page.insert_text((44, 70), subtitle, fontsize=9.0, fontname="helv", color=(0.85, 0.93, 0.88))
    y = 104

    for sec_title, lines in sections:
        if y > 760:
            page = doc.new_page(width=595, height=842)
            y = 48
        page.draw_rect(pymupdf.Rect(32, y - 12, 563, y + 4), color=(0.91, 0.95, 0.92), fill=(0.91, 0.95, 0.92))
        page.insert_text((40, y), sec_title, fontsize=10, fontname="helv", color=(0.08, 0.18, 0.14))
        y += 18
        for ln in lines:
            if y > 795:
                page = doc.new_page(width=595, height=842)
                y = 48
            page.insert_text((42, y), ln, fontsize=9.0, fontname="helv", color=(0.12, 0.12, 0.12))
            y += 14
        y += 8

    out_path = OUT_DIR / filename
    doc.save(out_path)
    doc.close()
    print(f"Created {out_path.name}")


COMMON_ENCLOSURES = [
    "01. Registered Sale Deed — Enclosed & Digitally Verified (IGRS Telangana)",
    "02. Link Documents / Ownership Chain (30 Years) — Enclosed",
    "03. Encumbrance Certificate (EC No. 88120/2026) — Enclosed (Nil Encumbrance)",
    "04. Site Photograph (Geo-Tagged WGS84) — Enclosed",
    "05. Property Tax Receipt (PT Receipt 2026-27 Paid) — Enclosed",
    "06. Approved Layout Copy (HMDA / GHMC Layout Proceeding) — Enclosed",
    "07. Demolition / Mortgage Affidavit (Notarized Rule 25 Single Window Undertaking) — Enclosed",
    "08. Soil Test Report (Geotechnical Investigation Report) — Enclosed",
    "09. Structural Design & Stability Certificate (IS 456 / IS 1893) — Enclosed",
    "10. Contractor's All Risks (CAR Insurance Policy Valid) — Enclosed",
    "11. Builder License / Developer Registration — Enclosed",
]


def main():
    # PASS CASE 01: Kompally / Dulapalle (Based on real Sunyuga Infra 1,081.95 sq.m HMDA Permit)
    write_official_pdf(
        "PASS_01_Kompally_Sunyuga_1S5F_Residential.pdf",
        "TG-bPASS COMPLETE APPLICATION DOSSIER — KOMPALLY / DULAPALLE (1S + 5F)",
        "Modeled on Real HMDA Permit 004020/BP/HMDA/0517/MED/2021 • G.O.Ms.No.168 & G.O.Ms.No.95/2026 Compliant",
        [
            ("1. REGISTERED SALE DEED & OWNERSHIP PARTICULARS (IGRS TELANGANA)", [
                "Document Type: Registered Sale Deed (Doc.No. 4412/2021, SRO Medchal)",
                "Project Title: Sunyuga Infra Residential Apartment (Dulapalle, Kompally)",
                "Applicant Name: M/S Sunyuga Infra Pvt Ltd",
                "Owner Name: M/S Sunyuga Infra Pvt Ltd",
                "Survey No.: 175/P",
                "Plot No.: 5/Part, 6/Part",
                "Mandal: DundigalGandimaisamma",
                "Revenue Village: Dulapalle",
                "Locality: Kompally",
                "Master Plan Zone: R1_CONTIGUOUS_URBAN",
                "Layout Status: APPROVED_LAYOUT",
                "SRO Basic Value (INR/sq.yd): 42000",
                "Geo-Coordinate Latitude (WGS84): 17.5418",
                "Geo-Coordinate Longitude (WGS84): 78.4782",
            ]),
            ("2. PHYSICAL SURVEY SKETCH & SITE GEOMETRY", [
                "Gross Plot Area (sq.m): 1081.95",
                "Road Widening Surrender (sq.m): 0.0",
                "Net Plot Area (sq.m): 1081.95",
                "Measured Plot Area (sq.m): 1081.95",
                "Plot Width (m): 30.0",
                "Plot Depth (m): 36.06",
                "Plot Polygon Shape: RECTANGULAR",
                "Declared Road Width Value: 12.2",
                "Declared Road Width Unit: M",
                "Measured Road Width (m): 12.2",
                "Water Body Type: NONE",
                "Natural Terrain Slope (%): 1.5",
                "Rock Formation Present: False",
            ]),
            ("3. ARCHITECTURAL BUILDING PLAN SCHEDULE (TABLE-III NON-HIGH-RISE)", [
                "Architectural Building Plan — Certified by Licensed Architect (CA/2018/92410)",
                "Occupancy Category: RESIDENTIAL_APARTMENT",
                "Number of Cellars: 0",
                "Has Stilt Floor: True",
                "Stilt Height (m): 2.85",
                "Above Ground Habitable Floors: 5",
                "Height Excl. Stilt/Podium (m): 14.80",
                "Total Physical Height (m): 17.65",
                "Building Length (m): 24.0",
                "Plinth Ground Coverage (sq.m): 517.2",
                "Total Habitable BUA (sq.m): 2586.05",
                "Residential Component BUA (sq.m): 2586.05",
                "BUA Up To 15m (sq.m): 2586.05",
                "Dwelling Units: 20",
                "Front Setback (m): 4.20",
                "Rear Setback (m): 5.10",
                "Side-1 Setback (m): 5.10",
                "Side-2 Setback (m): 5.10",
                "Tot-Lot Area (sq.m): 60.0",
                "Tot-Lot Min Width (m): 3.5",
                "Provided Parking Area (sq.m): 820.0",
                "Visitors Parking (sq.m): 90.0",
                "Staircase Width (m): 1.5",
                "Fire Turning Radius (m): 9.0",
            ]),
            ("4. SUSTAINABILITY & AMRUT 2.0 COMPLIANCE", [
                "Cool Roof Spec (G.O.50/2023): SRI=94, Refl=0.76, Emit=0.84",
                "Cool Roof SRI: 94",
                "RWH Pit Volume (m3): 35.0",
                "Rooftop Area (sq.m): 517.2",
                "Dual Piping System (G.O.49/2023): True",
                "Broadband CTI Duct (G.O.49/2023): True",
                "STP & SWM Plan (G.O.135/2017): True",
                "Solar Water Heating & BG: True",
                "EV Charging Provision: True",
                "EV Charging Bays (%): 15.0",
                "Rooftop Solar PV (kWp): 20.0",
                "Connected Electrical Load (kW): 60.0",
                "Estimated Construction Cost (INR): 42000000",
            ]),
            ("5. STATUTORY DOCUMENT ENCLOSURES CHECKLIST", COMMON_ENCLOSURES),
        ],
    )

    # PASS CASE 02: Gajularamaram / Qutubullapur (Based on real 376.23 sq.m Ramky Pearl Permit)
    write_official_pdf(
        "PASS_02_Gajularamaram_RamkyPearl_1S4F_Residential.pdf",
        "TG-bPASS COMPLETE APPLICATION DOSSIER — GAJULARAMARAM, QUTUBULLAPUR (1S + 4F)",
        "Modeled on Real Medchal/Qutubullapur Permit (376.23 sq.m, Sy.No. 48) • G.O.Ms.No.168 Table-III Compliant",
        [
            ("1. REGISTERED SALE DEED & OWNERSHIP PARTICULARS", [
                "Document Type: Registered Sale Deed (Doc.No. 3109/2020, SRO Qutubullapur)",
                "Project Title: Ramky Pearl Residential Plot 40P & 43 (Gajularamaram)",
                "Applicant Name: Smt. Sanampudi Aruna",
                "Owner Name: Smt. Sanampudi Aruna",
                "Survey No.: 48",
                "Plot No.: 40 Part and 43",
                "Mandal: Qutubullapur",
                "Revenue Village: Gajularamaram",
                "Locality: Gajularamaram",
                "Master Plan Zone: R1_CONTIGUOUS_URBAN",
                "Layout Status: APPROVED_LAYOUT",
                "SRO Basic Value (INR/sq.yd): 38000",
                "Geo-Coordinate Latitude (WGS84): 17.5234",
                "Geo-Coordinate Longitude (WGS84): 78.4192",
            ]),
            ("2. PHYSICAL SURVEY SKETCH & SITE GEOMETRY", [
                "Gross Plot Area (sq.m): 376.23",
                "Road Widening Surrender (sq.m): 0.0",
                "Net Plot Area (sq.m): 376.23",
                "Measured Plot Area (sq.m): 376.23",
                "Plot Width (m): 16.5",
                "Plot Depth (m): 22.8",
                "Plot Polygon Shape: RECTANGULAR",
                "Declared Road Width Value: 12.0",
                "Declared Road Width Unit: M",
                "Measured Road Width (m): 12.0",
                "Water Body Type: NONE",
                "Natural Terrain Slope (%): 1.0",
                "Rock Formation Present: False",
            ]),
            ("3. ARCHITECTURAL BUILDING PLAN SCHEDULE (TABLE-III NON-HIGH-RISE)", [
                "Architectural Building Plan — Certified by Licensed Technical Person",
                "Occupancy Category: RESIDENTIAL_APARTMENT",
                "Number of Cellars: 0",
                "Has Stilt Floor: True",
                "Stilt Height (m): 2.85",
                "Above Ground Habitable Floors: 4",
                "Height Excl. Stilt/Podium (m): 11.95",
                "Total Physical Height (m): 14.80",
                "Building Length (m): 17.0",
                "Plinth Ground Coverage (sq.m): 220.0",
                "Total Habitable BUA (sq.m): 880.0",
                "Residential Component BUA (sq.m): 880.0",
                "BUA Up To 15m (sq.m): 880.0",
                "Dwelling Units: 8",
                "Front Setback (m): 3.00",
                "Rear Setback (m): 2.10",
                "Side-1 Setback (m): 2.10",
                "Side-2 Setback (m): 2.10",
                "Provided Parking Area (sq.m): 280.0",
                "Visitors Parking (sq.m): 32.0",
                "Staircase Width (m): 1.25",
            ]),
            ("4. SUSTAINABILITY & AMRUT 2.0 COMPLIANCE", [
                "Cool Roof Spec (G.O.50/2023): SRI=92, Refl=0.74, Emit=0.82",
                "Cool Roof SRI: 92",
                "RWH Pit Volume (m3): 15.0",
                "Rooftop Area (sq.m): 220.0",
                "Dual Piping System (G.O.49/2023): True",
                "Broadband CTI Duct (G.O.49/2023): True",
                "EV Charging Provision: True",
                "EV Charging Bays (%): 12.0",
                "Rooftop Solar PV (kWp): 10.0",
                "Connected Electrical Load (kW): 35.0",
                "Estimated Construction Cost (INR): 18500000",
            ]),
            ("5. STATUTORY DOCUMENT ENCLOSURES CHECKLIST", COMMON_ENCLOSURES),
        ],
    )

    # PASS CASE 03: Madhapur / Khanamet Commercial Mid-Rise (Based on real Serilingampally Sy.No. 41/14)
    write_official_pdf(
        "PASS_03_Madhapur_Khanamet_Commercial_MidRise.pdf",
        "TG-bPASS COMPLETE COMMERCIAL DOSSIER — KHANAMET, MADHAPUR (1C + 1S + 5F)",
        "Modeled on Real Serilingampally Sy.No. 41/14 Parcel • Full Fire NOC + ECBC + Solar + EV + AMRUT 2.0 Compliant",
        [
            ("1. REGISTERED SALE DEED & OWNERSHIP PARTICULARS", [
                "Document Type: Registered Sale Deed (Doc.No. 15322/2017, SRO Serilingampally)",
                "Project Title: Khanamet Commercial Plaza (Madhapur, Serilingampally)",
                "Applicant Name: M/s Mahira Ventures Private Limited",
                "Owner Name: M/s Mahira Ventures Private Limited",
                "Survey No.: 41/14",
                "Plot No.: 1 & 2",
                "Mandal: Serilingampally",
                "Revenue Village: Khanamet",
                "Locality: Madhapur",
                "Master Plan Zone: COMMERCIAL",
                "Layout Status: APPROVED_LAYOUT",
                "SRO Basic Value (INR/sq.yd): 85000",
                "Geo-Coordinate Latitude (WGS84): 17.4562",
                "Geo-Coordinate Longitude (WGS84): 78.3741",
            ]),
            ("2. PHYSICAL SURVEY SKETCH & SITE GEOMETRY", [
                "Gross Plot Area (sq.m): 2400.0",
                "Road Widening Surrender (sq.m): 0.0",
                "Net Plot Area (sq.m): 2400.0",
                "Measured Plot Area (sq.m): 2400.0",
                "Plot Width (m): 48.0",
                "Plot Depth (m): 50.0",
                "Plot Polygon Shape: RECTANGULAR",
                "Declared Road Width Value: 24.0",
                "Declared Road Width Unit: M",
                "Measured Road Width (m): 24.0",
                "Water Body Type: NONE",
                "Natural Terrain Slope (%): 1.5",
                "Rock Formation Present: False",
            ]),
            ("3. ARCHITECTURAL BUILDING PLAN SCHEDULE (COMMERCIAL <= 18m)", [
                "Architectural Building Plan — Certified by Licensed Architect (CA/95/18201)",
                "Occupancy Category: COMMERCIAL_OFFICE",
                "Number of Cellars: 1",
                "Cellar Setback (m): 3.0",
                "Has Stilt Floor: True",
                "Stilt Height (m): 2.85",
                "Above Ground Habitable Floors: 5",
                "Height Excl. Stilt/Podium (m): 14.95",
                "Total Physical Height (m): 17.80",
                "Building Length (m): 32.0",
                "Plinth Ground Coverage (sq.m): 900.0",
                "Total Habitable BUA (sq.m): 4500.0",
                "Commercial Component BUA (sq.m): 4500.0",
                "Residential Component BUA (sq.m): 0.0",
                "BUA Up To 15m (sq.m): 4500.0",
                "Dwelling Units: 0",
                "Front Setback (m): 6.50",
                "Rear Setback (m): 6.50",
                "Side-1 Setback (m): 6.50",
                "Side-2 Setback (m): 6.50",
                "Tot-Lot Area (sq.m): 250.0",
                "Tot-Lot Min Width (m): 4.0",
                "Provided Parking Area (sq.m): 2100.0",
                "Visitors Parking (sq.m): 240.0",
                "Fire Escape Stair & Lift: True",
                "Fire Turning Radius (m): 12.0",
                "Staircase Width (m): 1.5",
            ]),
            ("4. SUSTAINABILITY, FIRE SAFETY & AMRUT 2.0 COMPLIANCE", [
                "Cool Roof Spec (G.O.50/2023): SRI=95, Refl=0.78, Emit=0.85",
                "Cool Roof SRI: 95",
                "RWH Pit Volume (m3): 60.0",
                "Rooftop Area (sq.m): 900.0",
                "Dual Piping System (G.O.49/2023): True",
                "Broadband CTI Duct (G.O.49/2023): True",
                "STP & SWM Plan (G.O.135/2017): True",
                "Solar Water Heating & BG: True",
                "TS-ECBC Certificate: True",
                "EV Charging Provision: True",
                "EV Charging Bays (%): 15.0",
                "Rooftop Solar PV (kWp): 40.0",
                "Connected Electrical Load (kW): 140.0",
                "Estimated Construction Cost (INR): 125000000",
            ]),
            ("5. STATUTORY DOCUMENT ENCLOSURES CHECKLIST", COMMON_ENCLOSURES + [
                "12. Provisional Fire NOC (TGFD Rc.3455/MSB/2026 Granted) — Enclosed",
            ]),
        ],
    )


if __name__ == "__main__":
    main()
