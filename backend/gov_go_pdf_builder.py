"""
Authentic Telangana State Government Order (G.O.Ms.No.) Gazette PDF Builder.
Generates formal MA&UD Gazette Notification PDFs styled after official Government of Telangana orders
(distinct from applicant architectural/deed PDFs).
"""
import hashlib
import textwrap
from typing import Dict, List
import fitz  # PyMuPDF


def _draw_state_emblem(pg, cx: float, cy: float):
    """Draws a crisp official-style circular Government Seal crest at top center of the G.O."""
    pg.draw_circle((cx, cy), 22, color=(0.10, 0.24, 0.16), fill=(0.98, 0.97, 0.93), width=1.4)
    pg.draw_circle((cx, cy), 18, color=(0.55, 0.42, 0.12), fill=None, width=0.8)
    # Stylized Kakatiya arch / pillar lines inside crest
    pg.draw_rect(fitz.Rect(cx - 8, cy - 5, cx + 8, cy + 7), color=(0.10, 0.24, 0.16), width=1.0)
    pg.draw_line((cx - 10, cy - 5), (cx + 10, cy - 5), color=(0.10, 0.24, 0.16), width=1.3)
    pg.draw_line((cx - 5, cy - 5), (cx - 5, cy + 7), color=(0.10, 0.24, 0.16), width=0.9)
    pg.draw_line((cx + 5, cy - 5), (cx + 5, cy + 7), color=(0.10, 0.24, 0.16), width=0.9)
    pg.insert_text((cx - 13, cy - 8), "GOVT OF", fontsize=5.0, fontname="hebo", color=(0.10, 0.24, 0.16))
    pg.insert_text((cx - 15, cy + 14), "TELANGANA", fontsize=4.8, fontname="hebo", color=(0.55, 0.42, 0.12))


def build_official_telangana_go_pdf(
    go_number: str,
    issue_date: str,
    department_branch: str,
    abstract_text: str,
    references_read: List[str],
    preamble_paragraphs: List[str],
    amendments: List[Dict[str, str]],
    signatory_name: str = "K. DANA KISHORE, I.A.S.",
    signatory_title: str = "SPECIAL CHIEF SECRETARY TO GOVERNMENT",
) -> bytes:
    """
    Creates an official Government of Telangana MA&UD G.O.Ms. PDF document.
    Each item in `amendments` contains:
      - parameter_key
      - rule_clause
      - parameter_label
      - previous_value
      - amended_value
      - unit
      - supersedes_citation
    """
    doc = fitz.open()
    pw, ph = 595, 842  # A4
    m = 46

    def new_gazette_page(is_first: bool = False):
        pg = doc.new_page(width=pw, height=ph)
        # Subtle off-white archival Gazette paper tint & double outer border
        pg.draw_rect(fitz.Rect(0, 0, pw, ph), color=None, fill=(0.992, 0.989, 0.976))
        pg.draw_rect(fitz.Rect(22, 22, pw - 22, ph - 22), color=(0.18, 0.18, 0.18), fill=None, width=1.1)
        pg.draw_rect(fitz.Rect(25, 25, pw - 25, ph - 25), color=(0.45, 0.45, 0.45), fill=None, width=0.4)
        if not is_first:
            pg.insert_text((m, 44), f"THE TELANGANA GAZETTE EXTRAORDINARY  •  {go_number} ({issue_date})", fontsize=7.8, fontname="tiro", color=(0.3, 0.3, 0.3))
            pg.draw_line((m, 49), (pw - m, 49), color=(0.5, 0.5, 0.5), width=0.5)
        return pg

    pg = new_gazette_page(is_first=True)

    # Top Gazette Masthead
    pg.insert_text((m, 42), "REGISTERED NO. HSE/TG-MAUD/2026", fontsize=7.2, fontname="tiro", color=(0.25, 0.25, 0.25))
    pg.insert_text((pw - m - 142, 42), "PART-I EXTRAORDINARY GAZETTE", fontsize=7.2, fontname="tiro", color=(0.25, 0.25, 0.25))
    _draw_state_emblem(pg, pw / 2.0, 66)

    y = 102
    pg.insert_textbox(
        fitz.Rect(m, y, pw - m, y + 18),
        "GOVERNMENT OF TELANGANA",
        fontsize=12.5,
        fontname="tibo",
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.06, 0.06, 0.06),
    )
    y += 17
    pg.insert_textbox(
        fitz.Rect(m, y, pw - m, y + 15),
        "ABSTRACT",
        fontsize=10.5,
        fontname="tibo",
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.06, 0.06, 0.06),
    )
    y += 18

    # Abstract Block
    for ln in textwrap.wrap(abstract_text, width=88):
        pg.insert_textbox(
            fitz.Rect(m + 8, y, pw - m - 8, y + 13),
            ln,
            fontsize=9.3,
            fontname="tiro",
            align=fitz.TEXT_ALIGN_CENTER,
            color=(0.1, 0.1, 0.1),
        )
        y += 11.5
    y += 6

    # Double horizontal statutory separator rule with Department Name, G.O. Number & Date
    pg.draw_line((m, y), (pw - m, y), color=(0.1, 0.1, 0.1), width=1.1)
    pg.draw_line((m, y + 2.5), (pw - m, y + 2.5), color=(0.1, 0.1, 0.1), width=0.5)
    y += 10
    pg.insert_textbox(
        fitz.Rect(m, y, pw - m, y + 14),
        department_branch.upper(),
        fontsize=9.6,
        fontname="tibo",
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.05, 0.05, 0.05),
    )
    y += 16
    pg.insert_text((m, y), go_number, fontsize=10.0, fontname="tibo", color=(0.05, 0.05, 0.05))
    pg.insert_text((pw - m - 110, y), f"Dated: {issue_date}", fontsize=9.8, fontname="tibo", color=(0.05, 0.05, 0.05))
    y += 6
    pg.draw_line((m, y), (pw - m, y), color=(0.1, 0.1, 0.1), width=0.8)
    y += 14

    # Read the following:-
    pg.insert_text((pw / 2.0 - 46, y), "Read the following:-", fontsize=9.4, fontname="tibo", color=(0.1, 0.1, 0.1))
    y += 14
    for idx, ref in enumerate(references_read, start=1):
        for li, ln in enumerate(textwrap.wrap(ref, width=82)):
            prefix = f"{idx}.  " if li == 0 else "     "
            pg.insert_text((m + 14, y), prefix + ln, fontsize=8.8, fontname="tiro", color=(0.12, 0.12, 0.12))
            y += 11.5
    y += 4
    pg.insert_textbox(fitz.Rect(m, y, pw - m, y + 12), "* * *", fontsize=9.5, fontname="tibo", align=fitz.TEXT_ALIGN_CENTER)
    y += 14

    # ORDER:
    pg.insert_text((m, y), "ORDER:", fontsize=10.0, fontname="tibo", color=(0.05, 0.05, 0.05))
    pg.draw_line((m, y + 2), (m + 40, y + 2), color=(0.05, 0.05, 0.05), width=0.8)
    y += 15

    for p_idx, para in enumerate(preamble_paragraphs, start=1):
        wrapped = textwrap.wrap(f"{p_idx}.   {para}", width=86)
        for ln in wrapped:
            if y > ph - 72:
                pg = new_gazette_page()
                y = 64
            pg.insert_text((m + 4, y), ln, fontsize=9.1, fontname="tiro", color=(0.08, 0.08, 0.08))
            y += 12.0
        y += 5

    # Formal Boxed Statutory Amendment Schedule Table (Machine + Human Readable)
    if y > ph - 170:
        pg = new_gazette_page()
        y = 64

    y += 4
    pg.insert_text(
        (m, y),
        "NOTIFICATION — SCHEDULE OF STATUTORY BUILDING RULE AMENDMENTS:",
        fontsize=9.4,
        fontname="tibo",
        color=(0.06, 0.18, 0.12),
    )
    y += 8

    # Table Header
    col_x = [m, m + 128, m + 286, m + 382, pw - m]
    hdr_h = 20
    pg.draw_rect(fitz.Rect(col_x[0], y, col_x[-1], y + hdr_h), color=(0.15, 0.15, 0.15), fill=(0.90, 0.92, 0.90), width=0.8)
    headers = ["Clause / Rule Key", "Statutory Parameter", "Earlier Norm", "Amended Norm"]
    for ci, h_txt in enumerate(headers):
        pg.insert_text((col_x[ci] + 4, y + 13), h_txt, fontsize=8.0, fontname="tibo", color=(0.05, 0.05, 0.05))
    y += hdr_h

    for am in amendments:
        row_h = 36
        if y + row_h > ph - 72:
            pg = new_gazette_page()
            y = 64
        pg.draw_rect(fitz.Rect(col_x[0], y, col_x[-1], y + row_h), color=(0.35, 0.35, 0.35), fill=(1, 1, 1), width=0.6)
        for cx_line in col_x[1:-1]:
            pg.draw_line((cx_line, y), (cx_line, y + row_h - 10), color=(0.55, 0.55, 0.55), width=0.5)
        pg.draw_line((col_x[0], y + row_h - 10), (col_x[-1], y + row_h - 10), color=(0.82, 0.82, 0.82), width=0.4)

        pg.insert_text((col_x[0] + 4, y + 14), str(am.get("rule_clause", ""))[:24], fontsize=7.6, fontname="tibo", color=(0.1, 0.1, 0.1))

        lbl_lines = textwrap.wrap(am.get("parameter_label", ""), width=27)[:2]
        for li, ll in enumerate(lbl_lines):
            pg.insert_text((col_x[1] + 4, y + 10 + li * 9.5), ll, fontsize=7.4, fontname="tiro", color=(0.1, 0.1, 0.1))

        unit = am.get("unit", "")
        pg.insert_text((col_x[2] + 5, y + 15), f"{am.get('previous_value', '')} {unit}".strip(), fontsize=8.0, fontname="tiro", color=(0.35, 0.15, 0.15))
        pg.insert_text((col_x[3] + 5, y + 15), f"{am.get('amended_value', '')} {unit}".strip(), fontsize=8.4, fontname="tibo", color=(0.06, 0.28, 0.14))

        # Official NIC/BuildNow e-Gazette DCR Schedule Code Strip at bottom of cell
        pg.insert_text(
            (col_x[0] + 4, y + row_h - 2.8),
            f"DCR-CODE: [{am['parameter_key']}] | EARLIER: {am.get('previous_value', '')} | GAZETTED: {am.get('amended_value', '')} {unit}".strip(),
            fontsize=6.2,
            fontname="cour",
            color=(0.28, 0.32, 0.30),
        )
        y += row_h

    # Closing Mandate & Governor Signature Block
    y += 14
    if y > ph - 145:
        pg = new_gazette_page()
        y = 68

    closing = (
        f"{len(preamble_paragraphs) + 1}.   The Metropolitan Commissioner, HMDA, the Commissioners of GHMC, "
        f"Cyberabad Municipal Corporation, Malkajgiri Municipal Corporation, FCDA, and the BuildNow Automated Scrutiny "
        f"Directorate shall enforce the above amended statutory norms with immediate effect on all pending and fresh building "
        f"permission applications."
    )
    for ln in textwrap.wrap(closing, width=86):
        pg.insert_text((m + 4, y), ln, fontsize=9.0, fontname="tiro", color=(0.08, 0.08, 0.08))
        y += 11.8

    y += 12
    pg.insert_textbox(
        fitz.Rect(m, y, pw - m, y + 14),
        "(BY ORDER AND IN THE NAME OF THE GOVERNOR OF TELANGANA)",
        fontsize=9.1,
        fontname="tibo",
        align=fitz.TEXT_ALIGN_CENTER,
        color=(0.05, 0.05, 0.05),
    )
    y += 28
    pg.insert_textbox(
        fitz.Rect(pw / 2.0, y, pw - m, y + 14),
        signatory_name,
        fontsize=9.5,
        fontname="tibo",
        align=fitz.TEXT_ALIGN_RIGHT,
        color=(0.05, 0.05, 0.05),
    )
    y += 12
    pg.insert_textbox(
        fitz.Rect(pw / 2.0 - 40, y, pw - m, y + 14),
        signatory_title,
        fontsize=8.3,
        fontname="tibo",
        align=fitz.TEXT_ALIGN_RIGHT,
        color=(0.15, 0.15, 0.15),
    )
    y += 18

    pg.draw_line((m, y), (pw - m, y), color=(0.6, 0.6, 0.6), width=0.5)
    y += 11
    pg.insert_text((m, y), "To:", fontsize=8.0, fontname="tibo")
    y += 10
    for rec in [
        "The Metropolitan Commissioner, Hyderabad Metropolitan Development Authority (HMDA), Hyderabad.",
        "The Commissioners, GHMC / Cyberabad Municipal Corporation / Malkajgiri Municipal Corporation.",
        "The Director General, Telangana Fire, Disaster Response, Emergency & Civil Defence Dept.",
        "The Director of Town and Country Planning (DTCP) & BuildNow Technical Scrutiny Cell.",
    ]:
        if y < ph - 44:
            pg.insert_text((m + 8, y), rec, fontsize=7.6, fontname="tiro", color=(0.2, 0.2, 0.2))
            y += 9.5

    raw_preview = f"{go_number}|{issue_date}|{len(amendments)}".encode("utf-8")
    digest = hashlib.sha256(raw_preview).hexdigest()[:20].upper()
    for i, p in enumerate(doc):
        p.insert_textbox(
            fitz.Rect(m, 28, pw - m, 40),
            "NIRMANSETU DEMONSTRATION - SIMULATED ORDER",
            fontsize=7,
            fontname="hebo",
            align=fitz.TEXT_ALIGN_CENTER,
            color=(0.58, 0.17, 0.08),
        )
        p.insert_text(
            (m, ph - 30),
            f"Telangana State e-Gazette Digital Verification Token: TG-MAUD-{digest}   •   Page {i+1} of {len(doc)}",
            fontsize=7.0,
            fontname="cour",
            color=(0.35, 0.35, 0.35),
        )

    out_bytes = doc.tobytes()
    doc.close()
    return out_bytes
