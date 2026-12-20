from collections import Counter
import json
import math
import re
from typing import Dict, List, Optional, Tuple

from .config import KB_DIR
from .gemini_client import call_gemini
from .rules_data import OFFICIAL_GO_URLS
from .schemas import ChatMessage, ChatResponse, ChatSourceCitation, ComplianceReport

_STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "he",
    "in", "is", "it", "its", "of", "on", "or", "that", "the", "to", "was", "were",
    "will", "with", "this", "these", "those", "can", "may", "not", "all", "any",
}


def _tokenize_ngrams(text: str) -> List[str]:
    words = [w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 1 and w not in _STOP_WORDS]
    bigrams = [f"{words[i]} {words[i + 1]}" for i in range(len(words) - 1)]
    return words + bigrams


class RegulatoryRAGIndex:
    """Indexes all Markdown & JSON regulatory rulebooks in hyderabad_rules_kb/ using pure-Python TF-IDF."""

    def __init__(self):
        self.chunks: List[Dict[str, str]] = []
        self._idf: Dict[str, float] = {}
        self._doc_vecs: List[Dict[str, float]] = []
        self._doc_norms: List[float] = []
        self._build_index()

    def _guess_url(self, text: str) -> Optional[str]:
        m_gov = re.search(r"http://127\.0\.0\.1:8001/gazette/pdfs/[^\s)\]`>]+", text)
        if m_gov:
            return m_gov.group(0)
        m = re.search(r"https://tg-bn-website-assets\.flowwlabs\.tech/[^\s)\]`>]+", text)
        if m:
            return m.group(0)
        tl = text.lower()
        if "95" in tl and "2026" in tl:
            return OFFICIAL_GO_URLS["GO_95_2026"]
        if "3455" in tl or "fire" in tl:
            return OFFICIAL_GO_URLS["FIRE_CIRCULAR_2026"]
        if "145" in tl:
            return OFFICIAL_GO_URLS["GO_145_2024"]
        if "143" in tl:
            return OFFICIAL_GO_URLS["GO_143_2024"]
        if "103" in tl or "15579" in tl:
            return OFFICIAL_GO_URLS["MEMO_15579_2022"]
        if "111" in tl:
            return OFFICIAL_GO_URLS["GO_111_1996"]
        if "393" in tl:
            return OFFICIAL_GO_URLS["GO_393_2013"]
        if "131" in tl or "lrs" in tl:
            return OFFICIAL_GO_URLS["GO_131_2020"]
        if "55" in tl and "cure" in tl:
            return OFFICIAL_GO_URLS["GO_55_2026"]
        if "16" in tl and "2026" in tl:
            return OFFICIAL_GO_URLS["GO_16_2026"]
        return OFFICIAL_GO_URLS["GO_168_2012"]

    def _build_index(self, dynamic_docs: Optional[List[Dict[str, str]]] = None):
        self.chunks = []
        if KB_DIR.exists():
            for md_path in sorted(KB_DIR.glob("*.md")):
                raw = md_path.read_text(encoding="utf-8", errors="ignore")
                sections = re.split(r"(?m)^(#{1,3}\s+.+)$", raw)
                curr_heading = md_path.stem
                for part in sections:
                    part_s = part.strip()
                    if not part_s:
                        continue
                    if re.match(r"^#{1,3}\s+", part_s):
                        curr_heading = part_s.lstrip("#").strip()
                        continue
                    if len(part_s) <= 1600:
                        self.chunks.append({
                            "file": md_path.name,
                            "heading": curr_heading,
                            "text": part_s,
                            "url": self._guess_url(part_s) or "",
                        })
                    else:
                        step = 1300
                        for i in range(0, len(part_s), step):
                            sub = part_s[i : i + 1600]
                            self.chunks.append({
                                "file": md_path.name,
                                "heading": curr_heading,
                                "text": sub,
                                "url": self._guess_url(sub) or "",
                            })

        if dynamic_docs:
            for d in dynamic_docs:
                self.chunks.insert(0, {
                    "file": d.get("file", "LIVE_GAZETTE.pdf"),
                    "heading": d.get("heading", "Live Telangana e-Gazette Order"),
                    "text": d.get("text", ""),
                    "url": d.get("url", ""),
                })

        self._idf = {}
        self._doc_vecs = []
        self._doc_norms = []
        if self.chunks:
            tokenized_docs = [_tokenize_ngrams(f"{c['heading']} {c['text']}") for c in self.chunks]
            n_docs = len(tokenized_docs)
            df: Counter[str] = Counter()
            for toks in tokenized_docs:
                for term in set(toks):
                    df[term] += 1
            self._idf = {
                term: math.log((n_docs + 1.0) / (count + 1.0)) + 1.0
                for term, count in df.items()
            }
            for toks in tokenized_docs:
                tf = Counter(toks)
                vec = {term: (1.0 + math.log(cnt)) * self._idf[term] for term, cnt in tf.items()}
                norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
                self._doc_vecs.append(vec)
                self._doc_norms.append(norm)

    def reload_with_dynamic_gazette(self, dynamic_docs: List[Dict[str, str]]):
        self._build_index(dynamic_docs=dynamic_docs)

    def retrieve(self, query: str, top_k: int = 6) -> List[Tuple[dict, float]]:
        if not self.chunks or not self._doc_vecs:
            return []
        q_toks = _tokenize_ngrams(query)
        q_tf = Counter(q_toks)
        q_vec = {term: (1.0 + math.log(cnt)) * self._idf[term] for term, cnt in q_tf.items() if term in self._idf}
        q_norm = math.sqrt(sum(v * v for v in q_vec.values())) or 1.0

        sims: List[float] = []
        for d_vec, d_norm in zip(self._doc_vecs, self._doc_norms):
            dot = sum(q_val * d_vec.get(term, 0.0) for term, q_val in q_vec.items())
            sims.append(dot / (q_norm * d_norm))

        # Boost exact GO / Memo / Rule identifiers found in query!
        q_tokens = re.findall(r"(?:g\.?o\.?\s*(?:ms\.?\s*no\.?\s*)?\d+|rc\.?\s*no\.?\s*\d+|esc-\d+|conf-\d+|table-[iv]+|3455|15579|111|393|145|143|95|65|50|45|55|131|49|17)", query.lower())
        if q_tokens:
            for idx, c in enumerate(self.chunks):
                hay = f"{c['heading']} {c['text']}".lower()
                for tk in q_tokens:
                    num = re.findall(r"\d+", tk)
                    if num and num[0] in hay:
                        sims[idx] += 0.14

        ranked = sorted(range(len(sims)), key=lambda i: sims[i], reverse=True)[:top_k]
        return [(self.chunks[i], float(sims[i])) for i in ranked if sims[i] > 0.01]


RAG_INDEX = RegulatoryRAGIndex()


def generate_executive_narrative(report: ComplianceReport) -> str:
    """Uses Gemini Flash to write a concise, empathetic, citizen-friendly summary STRICTLY grounded in deterministic findings."""
    top_issues = [
        f"- [{f.status}] {f.title}: Required={f.required_value}; Proposed={f.proposed_value} ({f.citation})"
        for f in report.findings
        if f.status in ("HARD_REJECT", "VIOLATION", "MISSING_DOCUMENT", "OFFICER_REVIEW")
    ][:8]
    conflicts_txt = [
        f"- [{c.conflict_id or c.rule_id}] {c.title}: {c.explanation}"
        for c in report.conflicts_resolved[:5]
    ]
    prompt = f"""
You are NirmanSetu's official Hyderabad Building Compliance Explainer AI.
Write a crisp 4-to-5 sentence plain-English executive summary for an applicant/architect.
STRICT RULE: You MUST NOT override or contradict any deterministic Pass/Fail/Escalate verdict below.

PROJECT: {report.project_title}
AUTHORITY: {report.jurisdiction.sanctioning_authority}
PATHWAY: {report.jurisdiction.pathway_label}
VERDICT: {report.overall_verdict} ({report.readiness_score_pct}% Readiness Score)
TOTAL ESTIMATED FEES: Rs. {report.fees_and_mortgage.total_estimated_statutory_charges_inr:,.0f}

KEY ISSUES:
{chr(10).join(top_issues) if top_issues else "None — 100% pre-scrutiny compliant!"}

2024-2026 AMENDMENT CONFLICTS RESOLVED:
{chr(10).join(conflicts_txt) if conflicts_txt else "None triggered."}
"""
    ans = call_gemini(prompt=prompt, temperature=0.15, timeout=18.0)
    if ans:
        return ans.strip()
    # Clean deterministic fallback
    if report.overall_verdict == "READY_FOR_SUBMISSION":
        return (
            f"Your application '{report.project_title}' is 100% compliant under {report.jurisdiction.sanctioning_authority} "
            f"({report.jurisdiction.pathway_label}) with {len(report.conflicts_resolved)} amendment conflict(s) automatically resolved "
            f"in accordance with 2026 Telangana Building Rules. Estimated statutory charges are Rs. {report.fees_and_mortgage.total_estimated_statutory_charges_inr:,.0f}."
        )
    return (
        f"Pre-submission audit for '{report.project_title}' routed to {report.jurisdiction.sanctioning_authority} returned "
        f"**{report.overall_verdict.replace('_', ' ')}** (Readiness: {report.readiness_score_pct}%). "
        f"Detected {report.counts['hard_rejects']} hard prohibition(s), {report.counts['violations']} violation(s), "
        f"{report.counts['missing_documents']} missing doc/NOC(s), and {report.counts['officer_reviews']} officer review trigger(s). "
        f"Review the cited Telangana GO clauses below or ask the NirmanSetu RAG Assistant for step-by-step remediation."
    )


def answer_regulatory_question(
    question: str,
    active_report: Optional[ComplianceReport],
    history: List[ChatMessage],
) -> ChatResponse:
    # Build retrieval query enriched with active project context if referencing "my" or "this"
    aug_query = question
    if active_report and any(w in question.lower() for w in ("my", "this", "why", "fail", "reject", "shortfall", "fee", "tdr", "setback", "fire", "buffer", "road")):
        issue_titles = " ".join([f.title for f in active_report.findings if f.status != "PASS"][:5])
        aug_query = f"{question} {active_report.project_title} {issue_titles}"

    retrieved = RAG_INDEX.retrieve(aug_query, top_k=6)
    citations = [
        ChatSourceCitation(
            kb_file=c["file"],
            section_heading=c["heading"][:90],
            relevance_score=round(score, 3),
            official_url=c["url"] or None,
        )
        for c, score in retrieved
    ]

    kb_context = "\n\n".join(
        [f"[SOURCE: {c['file']} | Section: {c['heading']}]\n{c['text']}" for c, _ in retrieved]
    )

    project_context = "No active compliance report attached."
    if active_report:
        findings_compact = [
            f"- {f.rule_id} [{f.status}] {f.title} | Req: {f.required_value} | Prop: {f.proposed_value} | Ref: {f.citation} | Note: {f.explanation}"
            for f in active_report.findings
        ]
        project_context = f"""
ACTIVE PROJECT COMPLIANCE REPORT ({active_report.report_id}):
- Title: {active_report.project_title}
- Verdict: {active_report.overall_verdict} ({active_report.readiness_score_pct}%)
- Municipal Corp / Area: {active_report.jurisdiction.municipal_corporation_or_area} ({active_report.jurisdiction.cure_zone})
- Sanctioning Authority: {active_report.jurisdiction.sanctioning_authority}
- Pathway: {active_report.jurisdiction.pathway_label}
- Statutory Road Width: {active_report.jurisdiction.statutory_road_width_m} m
- Effective Gross / Net Plot: {active_report.jurisdiction.effective_gross_plot_sqm} / {active_report.jurisdiction.net_plot_area_sqm} sq.m
- Setback Table Applied: {active_report.jurisdiction.setback_table_applied}
- Mandatory TDR (G.O.95/2026): Total {active_report.fees_and_mortgage.mandatory_tdr_total_sqm} sq.m (Permit: {active_report.fees_and_mortgage.mandatory_tdr_at_permit_sqm} sq.m, Before OC: {active_report.fees_and_mortgage.mandatory_tdr_before_oc_sqm} sq.m)
- Total Estimated Statutory Fees: Rs. {active_report.fees_and_mortgage.total_estimated_statutory_charges_inr:,.0f}
- All Rule Findings:
{chr(10).join(findings_compact[:22])}
"""

    hist_txt = "\n".join([f"{m.role.upper()}: {m.content}" for m in history[-6:]])

    system_inst = (
        "You are NirmanSetu AI — the authoritative Hyderabad Building Permit & Telangana Regulatory Intelligence Assistant "
        "(updated through G.O.Ms.No.95 dt 21-03-2026 and TGFD Circular Memo Rc.No.3455/MSB/2026 dt 07-10-2026). "
        "Answer strictly using the provided active project compliance report and official regulatory knowledge-base excerpts. "
        "Always cite exact G.O. numbers, dates, clauses, and page references. Never contradict the deterministic engine verdicts. "
        "Use plain Unicode symbols (≤, ≥, ×, ₹, sq.m) — never use LaTeX $...$ math delimiters. "
        "Be clear, concise, structured with bullet points where helpful, and give actionable remediation steps."
    )
    prompt = f"""
{project_context}

OFFICIAL HYDERABAD RULES KNOWLEDGE-BASE EXCERPTS:
{kb_context}

CONVERSATION HISTORY:
{hist_txt if hist_txt else "(New conversation)"}

USER QUESTION:
{question}
"""
    ai_ans = call_gemini(prompt=prompt, system_instruction=system_inst, temperature=0.15, timeout=22.0)
    if ai_ans:
        return ChatResponse(answer_markdown=ai_ans.strip(), citations=citations, used_gemini=True)

    # Grounded deterministic fallback if Gemini API is temporarily unavailable
    lines = ["### Grounded Regulatory Answer (Offline KB Retrieval)"]
    if active_report:
        lines.append(
            f"**Active Application:** `{active_report.project_title}` — **{active_report.overall_verdict}** "
            f"({active_report.jurisdiction.sanctioning_authority})."
        )
    if retrieved:
        top = retrieved[0][0]
        lines.append(f"\n**Most Relevant Rule Excerpt (`{top['file']}` — *{top['heading']}*):**\n")
        lines.append(top["text"][:900] + ("..." if len(top["text"]) > 900 else ""))
    else:
        lines.append("No matching regulatory clause found. Please specify a plot parameter, rule, or G.O. number.")
    return ChatResponse(answer_markdown="\n".join(lines), citations=citations, used_gemini=False)
