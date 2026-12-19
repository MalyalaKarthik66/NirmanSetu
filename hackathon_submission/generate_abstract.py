"""
Generates the strictly ONE-PAGE, FULL-HEIGHT Hackathon Submission Abstract for Team TryHackUs (NirmanSetu)
in editable Microsoft Word (.docx), interactive fillable Vector PDF (.pdf), and Markdown (.md).
"""

from pathlib import Path
import pymupdf
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

OUT_DIR = Path(__file__).resolve().parent
DOCX_V2_PATH = OUT_DIR / "TryHackUs_NirmanSetu_OnePage_Abstract_v2.docx"
DOCX_MAIN_PATH = OUT_DIR / "TryHackUs_NirmanSetu_OnePage_Abstract.docx"
PDF_PATH = OUT_DIR / "TryHackUs_NirmanSetu_OnePage_Abstract.pdf"
MD_PATH = OUT_DIR / "TryHackUs_NirmanSetu_OnePage_Abstract.md"

TEAM_NAME = "TryHackUs"
INSTITUTION = "Sreenidhi Institute of Science and Technology (SNIST) — Dept. of CSE (AI & ML)"
PROBLEM_TRACK = "Rejected Again: The Permit Puzzle"
PROJECT_TITLE = "NirmanSetu (నిర్మాణ సేతు) — Pre-Submission Building Plan Compliance & Live e-Gazette Regulatory Intelligence"

TEAM_MEMBERS = [
    {
        "name": "M. Karthik",
        "roll": "24311A66Q9",
        "email": "24311A66Q9@aiml.sreenidhi.edu.in",
        "contact": "+91 [Fill Contact No.]",
    },
    {
        "name": "R. Bhanu Prakash Reddy",
        "roll": "24311A66M4",
        "email": "24311A66M4@aiml.sreenidhi.edu.in",
        "contact": "+91 [Fill Contact No.]",
    },
    {
        "name": "V. Vinay Kumar",
        "roll": "25315A6631",
        "email": "25315A6631@aiml.sreenidhi.edu.in",
        "contact": "+91 [Fill Contact No.]",
    },
]

PROBLEM_STATEMENT_TEXT = (
    "Urban building regulations across Hyderabad and Telangana are fragmented across dozens of overlapping statutory "
    "documents, amendments, and circulars—including G.O.Ms.No. 168 (2012), G.O.Ms.No. 95 (2026), TGFD Fire Circular "
    "Memo Rc.No. 3455/MSB/2026, G.O.Ms.No. 99 (HYDRAA Lake/FTL & Nala buffers), CURE Zone jurisdiction orders (GHMC, "
    "Cyberabad & Malkajgiri Corporations), and Airport (AAI) elevation funnels. Because newer Government Orders partially "
    "supersede older tables, citizens, architects, and builders suffer repeated sequential rejections—fixing one issue "
    "only to be rejected weeks later for an overlooked setback, mandatory TDR slab, parking deficit, or missing NOC. "
    "Meanwhile, generic LLM compliance tools hallucinate numerical thresholds and guess dangerously on uncodified edge cases."
)

APPROACH_INTRO = (
    "NirmanSetu replaces multi-round municipal permit rejections with a single, deterministic, citation-backed pre-submission "
    "audit before an applicant files on TG-bPASS / BuildNow—combining a zero-hallucination statutory rule engine, visual "
    "2D setback blueprint diagnostics, grounded RAG explainability, and autonomous Telangana e-Gazette rule synchronization:"
)

APPROACH_PILLARS = [
    (
        "1. 3-Layer Hybrid Multi-PDF Input Extractor",
        "Ingests real 5-document submission bundles (Sale Deed, Survey & Master Plan Land-Use Extract, Architectural "
        "Area/Setback Schedule, Structural Stability Certificate, and NOC Declarations) via Layer-1 PyMuPDF coordinate/regex "
        "parsing, Layer-2 line-level table & NOC status isolation, and Layer-3 Gemini schema normalization with field provenance.",
    ),
    (
        "2. Supersession-Aware Deterministic Rule-Card Engine & 2D Blueprint Visualizer",
        "Evaluates 20+ statutory rule matrices in one pass—BuildNow pathway routing (Instant Registration vs. Self-Certification "
        "vs. Single-Window), Master Plan road-widening & net-plot deduction, G.O.168/G.O.95 setbacks (rendered on an interactive "
        "2D SVG Plot & Setback Map), mandatory TDR floor bands, parking/stilt norms, 10% mortgage & statutory fee estimation, "
        "Lake FTL/Nala buffers, and Fire/AAI NOCs—always applying the latest superseding G.O.",
    ),
    (
        "3. Town Planning Officer Escalation Desk (Zero Guessing on Anomalies)",
        "Whenever an application triggers an uncodified conflict (e.g., mismatched Revenue vs. Master Plan land use, heritage "
        "or defence buffer overlap, or irregular plot geometry outside statutory tables), NirmanSetu refuses to guess and "
        "automatically compiles a structured Statutory Escalation Dossier for a human Town Planning Officer.",
    ),
    (
        "4. Session-Isolated Grounded RAG Regulatory AI Assistant",
        "Every verification run opens an isolated, project-scoped RAG assistant grounded strictly on the active compliance "
        "audit and indexed Telangana G.O. corpus—explaining why any clause failed in plain language with exact G.O. citations and fixes.",
    ),
    (
        "5. Autonomous Live e-Gazette Web Scraper & 2-Layer AI Rule Compiler",
        "Continuously scrapes official MA&UD e-Gazette notifications, downloads newly published G.O.Ms.No. PDFs, compiles "
        "amended thresholds (such as Rooftop Solar PV kWp mandates, EV Charging Bay %, and revised Fire/Setback triggers) via a "
        "2-Layer PyMuPDF + Gemini extractor, hot-reloads active JSON rule cards, and tags affected checks as 'Recently Updated via e-Gazette'.",
    ),
]

UPCOMING_FEATURE_TITLE = "Upcoming Addition — Way2News-Style Civic, Construction & Government Rules News Feed:"
UPCOMING_FEATURE_TEXT = (
    "We are shortly adding an integrated, Way2News-inspired short-format ('60-word crisp card') Regulatory & Construction "
    "News Feed inside NirmanSetu. Citizens, architects, and builders receive instant, vernacular-friendly (English & Telugu) "
    "digest cards on newly issued Telangana Government Orders, GHMC/HMDA/HYDRAA enforcement circulars, TDR & Lake FTL updates, "
    "municipal fee revisions, and local infrastructure alerts—filtered by zone and linked directly to the official Gazette PDF."
)

VALIDATION_AND_STACK_TEXT = (
    "Verified across 14 end-to-end Hyderabad multi-PDF submission bundles (10 Phase-1 + 4 Phase-2 live Gazette amendment "
    "scenarios). Built with FastAPI, Python Deterministic JSON Rule-Card Engine, PyMuPDF, Google Gemini API (3-Layer PDF "
    "Extraction, Session-Isolated Grounded RAG & 2-Layer Gazette Compiler), and React + TypeScript + Tailwind Civic UI—cutting "
    "3–5 rounds of avoidable rejections down to one transparent, citizen-friendly pre-submission check."
)


def set_cell_shading(cell, color_hex: str):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=65, bottom=65, left=95, right=95):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="C7C2B4", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(borders)


def add_section_heading(doc, text: str, space_before_pt: float = 8.0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before_pt)
    p.paragraph_format.space_after = Pt(3.5)
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="6" w:space="2" w:color="163828"/>'
        f"</w:pBdr>"
    )
    pPr.append(pBdr)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(10.2)
    r.font.color.rgb = RGBColor(0x16, 0x38, 0x28)
    return p


def build_docx() -> Document:
    doc = Document()
    for section in doc.sections:
        section.page_width = Inches(8.27)    # A4 width
        section.page_height = Inches(11.69)  # A4 height
        section.top_margin = Inches(0.38)
        section.bottom_margin = Inches(0.36)
        section.left_margin = Inches(0.45)
        section.right_margin = Inches(0.45)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(9.15)
    normal.font.color.rgb = RGBColor(0x1C, 0x24, 0x21)

    # Top Header Banner Table
    hdr_tbl = doc.add_table(rows=1, cols=1)
    hdr_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cell = hdr_tbl.cell(0, 0)
    set_cell_shading(hdr_cell, "163828")
    set_cell_margins(hdr_cell, top=105, bottom=105, left=145, right=145)

    p_top = hdr_cell.paragraphs[0]
    p_top.paragraph_format.space_before = Pt(0)
    p_top.paragraph_format.space_after = Pt(2)
    r_tag = p_top.add_run(f"HACKATHON ONE-PAGE ABSTRACT  |  TEAM: {TEAM_NAME.upper()}  |  PROBLEM: {PROBLEM_TRACK.upper()}")
    r_tag.bold = True
    r_tag.font.size = Pt(8.5)
    r_tag.font.color.rgb = RGBColor(0xA7, 0xF3, 0xD0)

    p_title = hdr_cell.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    r_title = p_title.add_run("NirmanSetu — Pre-Submission Building Plan Compliance & Live e-Gazette Intelligence")
    r_title.bold = True
    r_title.font.size = Pt(12.5)
    r_title.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    p_inst = hdr_cell.add_paragraph()
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(0)
    r_inst = p_inst.add_run(INSTITUTION)
    r_inst.font.size = Pt(8.6)
    r_inst.font.color.rgb = RGBColor(0xD8, 0xEB, 0xE0)

    # 1. Team Details
    add_section_heading(doc, f"1. TEAM DETAILS — TEAM {TEAM_NAME.upper()}", space_before_pt=6.5)

    t_tbl = doc.add_table(rows=len(TEAM_MEMBERS) + 1, cols=4)
    t_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_tbl, color="BFC9C2", sz="4")
    col_widths = [Inches(2.02), Inches(1.12), Inches(2.65), Inches(1.58)]
    headers = ["Team Member Name", "Roll Number", "College Email Address", "Contact Number"]

    for idx, h_text in enumerate(headers):
        c = t_tbl.cell(0, idx)
        c.width = col_widths[idx]
        c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(c, "E8F0EB")
        set_cell_margins(c, top=55, bottom=55, left=85, right=85)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(h_text)
        run.bold = True
        run.font.size = Pt(8.95)
        run.font.color.rgb = RGBColor(0x16, 0x38, 0x28)

    for r_i, m in enumerate(TEAM_MEMBERS, start=1):
        vals = [m["name"], m["roll"], m["email"], m["contact"]]
        for c_i, val in enumerate(vals):
            c = t_tbl.cell(r_i, c_i)
            c.width = col_widths[c_i]
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_shading(c, "FFFFFF" if r_i % 2 == 1 else "FAF9F5")
            set_cell_margins(c, top=50, bottom=50, left=85, right=85)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(val)
            run.font.size = Pt(8.9)
            if c_i == 0:
                run.bold = True

    # 2. Problem Statement
    add_section_heading(doc, "2. PROBLEM STATEMENT — \"REJECTED AGAIN: THE PERMIT PUZZLE\"", space_before_pt=8.0)

    p_prob = doc.add_paragraph()
    p_prob.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_prob.paragraph_format.space_before = Pt(0)
    p_prob.paragraph_format.space_after = Pt(3.5)
    p_prob.paragraph_format.line_spacing = 1.16
    r_prob = p_prob.add_run(PROBLEM_STATEMENT_TEXT)
    r_prob.font.size = Pt(9.45)

    # 3. Proposed Approach
    add_section_heading(doc, "3. PROPOSED APPROACH & COMPLETE SYSTEM ARCHITECTURE (NIRMANSETU)", space_before_pt=7.5)

    p_intro = doc.add_paragraph()
    p_intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_intro.paragraph_format.space_before = Pt(0)
    p_intro.paragraph_format.space_after = Pt(4.5)
    p_intro.paragraph_format.line_spacing = 1.16
    r_intro = p_intro.add_run(APPROACH_INTRO)
    r_intro.font.size = Pt(9.45)

    for idx_p, (title, body) in enumerate(APPROACH_PILLARS):
        p_b = doc.add_paragraph()
        p_b.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_b.paragraph_format.left_indent = Inches(0.10)
        p_b.paragraph_format.space_before = Pt(0)
        p_b.paragraph_format.space_after = Pt(7.0 if idx_p == len(APPROACH_PILLARS) - 1 else 4.2)
        p_b.paragraph_format.line_spacing = 1.15
        rt = p_b.add_run(f"{title}: ")
        rt.bold = True
        rt.font.size = Pt(9.35)
        rt.font.color.rgb = RGBColor(0x16, 0x38, 0x28)
        rb = p_b.add_run(body)
        rb.font.size = Pt(9.35)

    # 4. Upcoming Feature Callout Box (Way2News-style Construction & Regulatory News Feed)
    up_tbl = doc.add_table(rows=1, cols=1)
    up_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(up_tbl, color="D6B66E", sz="6")
    up_cell = up_tbl.cell(0, 0)
    set_cell_shading(up_cell, "FFF9EB")
    set_cell_margins(up_cell, top=85, bottom=85, left=115, right=115)

    p_up = up_cell.paragraphs[0]
    p_up.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_up.paragraph_format.space_before = Pt(0)
    p_up.paragraph_format.space_after = Pt(0)
    p_up.paragraph_format.line_spacing = 1.16
    ru_t = p_up.add_run(f"4. {UPCOMING_FEATURE_TITLE.upper()} ")
    ru_t.bold = True
    ru_t.font.size = Pt(9.35)
    ru_t.font.color.rgb = RGBColor(0x7A, 0x4B, 0x00)
    ru_b = p_up.add_run(UPCOMING_FEATURE_TEXT)
    ru_b.font.size = Pt(9.3)
    ru_b.font.color.rgb = RGBColor(0x2B, 0x23, 0x12)

    # Compact 6pt gap between the two bottom callout boxes
    p_sp2 = doc.add_paragraph()
    p_sp2.paragraph_format.space_before = Pt(0)
    p_sp2.paragraph_format.space_after = Pt(0)
    p_sp2.paragraph_format.line_spacing = 1.0
    r_sp = p_sp2.add_run(" ")
    r_sp.font.size = Pt(6.0)

    # 5. Validation, Tech Stack & Civic Impact Box
    ft_tbl = doc.add_table(rows=1, cols=1)
    ft_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(ft_tbl, color="B8C9BE", sz="6")
    ft_cell = ft_tbl.cell(0, 0)
    set_cell_shading(ft_cell, "F2F6F3")
    set_cell_margins(ft_cell, top=85, bottom=85, left=115, right=115)

    p_ft = ft_cell.paragraphs[0]
    p_ft.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_ft.paragraph_format.space_before = Pt(0)
    p_ft.paragraph_format.space_after = Pt(0)
    p_ft.paragraph_format.line_spacing = 1.16
    r_ft1 = p_ft.add_run("5. VALIDATION, TECH STACK & MEASURABLE CIVIC IMPACT: ")
    r_ft1.bold = True
    r_ft1.font.size = Pt(9.3)
    r_ft1.font.color.rgb = RGBColor(0x16, 0x38, 0x28)
    r_ft2 = p_ft.add_run(VALIDATION_AND_STACK_TEXT)
    r_ft2.font.size = Pt(9.25)

    doc.save(str(DOCX_V2_PATH))
    saved_main = False
    try:
        doc.save(str(DOCX_MAIN_PATH))
        saved_main = True
    except PermissionError:
        # User currently has TryHackUs_NirmanSetu_OnePage_Abstract.docx open in MS Word
        saved_main = False
    return saved_main


def build_pdf():
    rows_html = "".join(
        f"""
        <tr style="background-color: {'#FFFFFF' if idx % 2 == 0 else '#FAF9F5'};">
            <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; font-weight: bold; color: #16241D;">{m['name']}</td>
            <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; font-family: monospace; color: #163828;">{m['roll']}</td>
            <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; color: #1E3A5F;">{m['email']}</td>
            <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; color: #3F3F46;">+91 </td>
        </tr>
        """
        for idx, m in enumerate(TEAM_MEMBERS)
    )

    pillars_html = "".join(
        f"""
        <p style="margin: 0 0 4.2pt 6pt; line-height: 1.22; font-size: 8.9pt; text-align: justify;">
            <b style="color: #163828;">{title}:</b> {body}
        </p>
        """
        for title, body in APPROACH_PILLARS
    )

    html = f"""
    <html>
    <body style="font-family: sans-serif; color: #1C2421; margin: 0; padding: 0;">
        <div style="background-color: #163828; color: #FFFFFF; padding: 10pt 13pt; border-radius: 4pt;">
            <div style="font-size: 8.1pt; font-weight: bold; color: #A7F3D0; letter-spacing: 0.4pt;">
                HACKATHON ONE-PAGE ABSTRACT &nbsp;|&nbsp; TEAM: {TEAM_NAME.upper()} &nbsp;|&nbsp; TRACK: {PROBLEM_TRACK.upper()}
            </div>
            <div style="font-size: 12.6pt; font-weight: bold; color: #FFFFFF; margin-top: 2.5pt;">
                NirmanSetu — Pre-Submission Building Plan Compliance &amp; Live e-Gazette Intelligence
            </div>
            <div style="font-size: 8.4pt; color: #D8EBE0; margin-top: 2pt;">
                {INSTITUTION}
            </div>
        </div>

        <div style="margin-top: 8pt; font-size: 9.6pt; font-weight: bold; color: #163828; border-bottom: 1.2pt solid #163828; padding-bottom: 2pt;">
            1. TEAM DETAILS — TEAM {TEAM_NAME.upper()}
        </div>
        <table style="width: 100%; border-collapse: collapse; margin-top: 4.5pt; font-size: 8.7pt;">
            <tr style="background-color: #E8F0EB; color: #163828; font-weight: bold;">
                <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; width: 28%;">Team Member Name</td>
                <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; width: 15%;">Roll Number</td>
                <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; width: 36%;">College Email Address</td>
                <td style="padding: 5pt 7pt; border: 0.6pt solid #BFC9C2; width: 21%;">Contact Number</td>
            </tr>
            {rows_html}
        </table>

        <div style="margin-top: 8pt; font-size: 9.6pt; font-weight: bold; color: #163828; border-bottom: 1.2pt solid #163828; padding-bottom: 2pt;">
            2. PROBLEM STATEMENT — &ldquo;REJECTED AGAIN: THE PERMIT PUZZLE&rdquo;
        </div>
        <p style="margin: 4pt 0 0 0; font-size: 8.95pt; line-height: 1.24; text-align: justify;">
            {PROBLEM_STATEMENT_TEXT}
        </p>

        <div style="margin-top: 8pt; font-size: 9.6pt; font-weight: bold; color: #163828; border-bottom: 1.2pt solid #163828; padding-bottom: 2pt;">
            3. PROPOSED APPROACH &amp; COMPLETE SYSTEM ARCHITECTURE (NIRMANSETU)
        </div>
        <p style="margin: 4pt 0 4.5pt 0; font-size: 8.95pt; line-height: 1.22; text-align: justify;">
            {APPROACH_INTRO}
        </p>
        {pillars_html}

        <div style="margin-top: 6.5pt; background-color: #FFF9EB; border: 1pt solid #D6B66E; padding: 7.5pt 10pt; border-radius: 3pt;">
            <p style="margin: 0; font-size: 8.85pt; line-height: 1.22; text-align: justify; color: #2B2312;">
                <b style="color: #7A4B00;">4. {UPCOMING_FEATURE_TITLE.upper()}</b> {UPCOMING_FEATURE_TEXT}
            </p>
        </div>

        <div style="margin-top: 6.5pt; background-color: #F2F6F3; border: 0.8pt solid #B8C9BE; padding: 7pt 10pt; border-radius: 3pt;">
            <p style="margin: 0; font-size: 8.75pt; line-height: 1.22; text-align: justify;">
                <b style="color: #163828;">5. VALIDATION, TECH STACK &amp; MEASURABLE CIVIC IMPACT:</b> {VALIDATION_AND_STACK_TEXT}
            </p>
        </div>
    </body>
    </html>
    """

    raw_pdf = OUT_DIR / "_raw_story.pdf"
    story = pymupdf.Story(html=html)
    writer = pymupdf.DocumentWriter(str(raw_pdf))
    mediabox = pymupdf.paper_rect("a4")  # 595 x 842 pt
    where = mediabox + (28, 24, -28, -24)

    more = 1
    page_count = 0
    while more:
        device = writer.begin_page(mediabox)
        more, _ = story.place(where)
        story.draw(device)
        writer.end_page()
        page_count += 1
    writer.close()
    del writer

    pdf_doc = pymupdf.open(str(raw_pdf))
    assert pdf_doc.page_count == 1, f"Expected strictly 1 page, got {pdf_doc.page_count} pages!"
    page = pdf_doc[0]
    plus91_hits = page.search_for("+91")
    for idx, rect in enumerate(plus91_hits[:3]):
        widget = pymupdf.Widget()
        widget.field_name = f"contact_member_{idx + 1}"
        widget.field_label = f"Contact Number - {TEAM_MEMBERS[idx]['name']}"
        widget.field_type = pymupdf.PDF_WIDGET_TYPE_TEXT
        widget.field_value = ""
        widget.text_font = "Helv"
        widget.text_fontsize = 8.6
        widget.text_color = (0.09, 0.14, 0.11)
        widget.border_color = (0.75, 0.79, 0.76)
        widget.border_width = 0.4
        widget.fill_color = (0.98, 0.99, 0.98)
        widget.rect = pymupdf.Rect(rect.x1 + 3, rect.y0 - 1.5, 560, rect.y1 + 2.0)
        page.add_widget(widget)

    try:
        pdf_doc.save(str(PDF_PATH), deflate=True)
    except PermissionError:
        pdf_doc.save(str(OUT_DIR / "TryHackUs_NirmanSetu_OnePage_Abstract_Full.pdf"), deflate=True)
    pdf_doc.close()
    try:
        raw_pdf.unlink(missing_ok=True)
    except OSError:
        pass
    return page_count


def build_markdown():
    rows_md = "\n".join(
        f"| **{m['name']}** | `{m['roll']}` | {m['email']} | `{m['contact']}` |"
        for m in TEAM_MEMBERS
    )
    pillars_md = "\n".join(f"- **{t}:** {b}" for t, b in APPROACH_PILLARS)
    md = f"""# {PROJECT_TITLE}
**Team Name:** `{TEAM_NAME}`  |  **Problem Track:** *{PROBLEM_TRACK}*  
**Institution:** {INSTITUTION}

## 1. Team Details
| Team Member Name | Roll Number | College Email Address | Contact Number |
| :--- | :--- | :--- | :--- |
{rows_md}

## 2. Problem Statement
{PROBLEM_STATEMENT_TEXT}

## 3. Proposed Approach & Complete System Architecture
{APPROACH_INTRO}

{pillars_md}

## 4. {UPCOMING_FEATURE_TITLE}
{UPCOMING_FEATURE_TEXT}

## 5. Validation, Tech Stack & Measurable Civic Impact
{VALIDATION_AND_STACK_TEXT}
"""
    MD_PATH.write_text(md, encoding="utf-8")


if __name__ == "__main__":
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    saved_main = build_docx()
    pages = build_pdf()
    build_markdown()
    print(f"Generated Full DOCX: {DOCX_V2_PATH} (also updated main DOCX={saved_main})")
    print(f"Generated PDF ({pages} page): {PDF_PATH}")
