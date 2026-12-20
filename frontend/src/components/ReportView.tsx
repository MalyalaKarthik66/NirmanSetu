import React, { useState } from 'react';
import {
  Bot,
  ChevronDown,
  ChevronUp,
  Download,
  ExternalLink,
  FileCheck2,
  GitBranch,
  IndianRupee,
  Map as MapIcon,
  ShieldAlert,
  Sparkles,
} from 'lucide-react';
import { getDossierPdfUrl } from '../api';
import type { ComplianceReport, RuleFinding } from '../types';
import { SiteSetbackMap } from './SiteSetbackMap';
import { SimpleMarkdown } from './SimpleMarkdown';
import { StatusBadge } from './StatusBadge';

type SubTab = 'RULES' | 'MAP' | 'XDOC' | 'FEES' | 'DOCS';

export const ReportView: React.FC<{
  report: ComplianceReport;
  onOpenChat: () => void;
  onOpenOfficerDesk: () => void;
}> = ({ report, onOpenChat, onOpenOfficerDesk }) => {
  const [subTab, setSubTab] = useState<SubTab>('RULES');
  const [filter, setFilter] = useState<'ALL' | 'ISSUES' | 'CONFLICTS' | 'PASS' | 'ESCALATE'>('ALL');
  const [expanded, setExpanded] = useState<Record<string, boolean>>({});

  const toggle = (id: string) => setExpanded((prev) => ({ ...prev, [id]: !prev[id] }));

  const filteredFindings = report.findings.filter((f: RuleFinding) => {
    if (filter === 'ISSUES') return ['VIOLATION', 'HARD_REJECT', 'MISSING_DOCUMENT'].includes(f.status);
    if (filter === 'CONFLICTS') return f.status === 'CONFLICT_RESOLVED' || Boolean(f.conflict_id);
    if (filter === 'PASS') return f.status === 'PASS';
    if (filter === 'ESCALATE') return f.status === 'OFFICER_REVIEW';
    return true;
  });

  const verdictBorder =
    report.overall_verdict === 'READY_FOR_SUBMISSION'
      ? 'border-[#9EC6A8] bg-[#EFF6F1]'
      : report.overall_verdict === 'NEEDS_OFFICER_REVIEW'
      ? 'border-[#AFC4DC] bg-[#EEF3F9]'
      : report.overall_verdict === 'CONDITIONAL_SHORTFALL'
      ? 'border-[#E6CFA0] bg-[#FDF6E7]'
      : 'border-[#E5B0AB] bg-[#FDF0EE]';

  return (
    <div className="space-y-6">
      {/* Verdict Hero Banner */}
      <div className={`rounded-2xl border p-4 sm:p-6 md:p-7 ${verdictBorder}`}>
        <div className="flex flex-col sm:flex-row sm:flex-wrap items-start justify-between gap-4 sm:gap-5">
          <div className="space-y-2 max-w-3xl min-w-0">
            <div className="flex flex-wrap items-center gap-2">
              <StatusBadge status={report.overall_verdict} />
              <span className="font-mono text-xs text-muted">{report.report_id}</span>
              <span className="text-xs text-muted">• {report.jurisdiction.municipal_corporation_or_area}</span>
              {report.gazette_sync_active && (
                <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-[10.5px] font-bold bg-[#1F3A2D] text-white">
                  <Sparkles className="w-3 h-3" /> Live e-Gazette Rules Active
                </span>
              )}
            </div>
            <h2 className="font-serif text-2xl sm:text-3xl font-semibold text-ink break-words">{report.project_title}</h2>
            <p className="text-sm font-semibold text-ink">{report.verdict_headline}</p>
            <div className="text-sm text-muted">
              <SimpleMarkdown content={report.ai_executive_summary} />
            </div>
            <div className="flex flex-wrap gap-2 pt-2">
              <a
                href={getDossierPdfUrl(report.report_id)}
                target="_blank"
                rel="noreferrer"
                className="btn-civic px-3.5 sm:px-4 py-2 text-xs inline-flex items-center gap-1.5"
              >
                <Download className="w-3.5 h-3.5" />
                Download Verified Dossier PDF
              </a>
              <button onClick={onOpenChat} className="btn-outline-civic px-3.5 sm:px-4 py-2 text-xs inline-flex items-center gap-1.5">
                <Bot className="w-3.5 h-3.5" />
                Ask RAG Assistant
              </button>
              {report.officer_escalations.length > 0 && (
                <button onClick={onOpenOfficerDesk} className="btn-outline-civic px-3.5 sm:px-4 py-2 text-xs inline-flex items-center gap-1.5">
                  <ShieldAlert className="w-3.5 h-3.5 text-[#1F4470]" />
                  Officer Escalation Desk ({report.officer_escalations.length})
                </button>
              )}
            </div>
          </div>

          {/* Readiness Score Badge */}
          <div className="bg-white border border-borderwarm rounded-2xl px-5 sm:px-6 py-3.5 sm:py-4 text-center shadow-sm w-full sm:w-auto sm:min-w-[140px]">
            <p className="text-[10px] font-semibold uppercase tracking-widest text-muted">Readiness</p>
            <p className="font-serif text-3xl sm:text-4xl font-semibold text-civic-800 my-1">{report.readiness_score_pct}%</p>
            <p className="text-[10.5px] font-mono text-muted">
              {report.counts.passed} Pass • {report.counts.conflicts_resolved} Conf
            </p>
          </div>
        </div>

        {/* Jurisdiction & Authority Summary Strip */}
        <div className="mt-5 pt-4 border-t border-black/10 grid grid-cols-2 md:grid-cols-4 gap-3 text-xs">
          <div>
            <p className="text-[10px] uppercase tracking-wider font-semibold text-muted">Sanctioning Authority</p>
            <p className="font-semibold text-ink mt-0.5">{report.jurisdiction.sanctioning_authority}</p>
          </div>
          <div>
            <p className="text-[10px] uppercase tracking-wider font-semibold text-muted">Approval Pathway</p>
            <p className="font-semibold text-ink mt-0.5">{report.jurisdiction.approval_pathway.replace(/_/g, ' ')}</p>
          </div>
          <div>
            <p className="text-[10px] uppercase tracking-wider font-semibold text-muted">Statutory Road &amp; Plot</p>
            <p className="font-mono font-semibold text-ink mt-0.5">
              {report.jurisdiction.statutory_road_width_m}m road • {report.jurisdiction.net_plot_area_sqm} sq.m
            </p>
          </div>
          <div>
            <p className="text-[10px] uppercase tracking-wider font-semibold text-muted">Active Setback Matrix</p>
            <p className="font-semibold text-ink mt-0.5">{report.jurisdiction.setback_table_applied}</p>
          </div>
        </div>
      </div>

      {/* Sub-Navigation Pills */}
      <div className="flex overflow-x-auto sm:flex-wrap gap-2 border-b border-borderwarm pb-3 -mx-1 px-1">
        {[
          { id: 'RULES' as SubTab, label: `Compliance & Amendments (${report.findings.length})`, icon: <GitBranch className="w-4 h-4 shrink-0" /> },
          { id: 'MAP' as SubTab, label: '2D Setback & Buffer Map', icon: <MapIcon className="w-4 h-4 shrink-0" /> },
          { id: 'XDOC' as SubTab, label: `Cross-Document Chain (${report.cross_doc_audit.length})`, icon: <FileCheck2 className="w-4 h-4 shrink-0" /> },
          { id: 'FEES' as SubTab, label: 'Fees, TDR & Mortgage', icon: <IndianRupee className="w-4 h-4 shrink-0" /> },
          { id: 'DOCS' as SubTab, label: `Checklist (${report.document_checklist.length})`, icon: <Sparkles className="w-4 h-4 shrink-0" /> },
        ].map((t) => (
          <button
            key={t.id}
            onClick={() => setSubTab(t.id)}
            className={`px-3.5 sm:px-4 py-2 rounded-lg text-xs font-semibold inline-flex items-center gap-2 border transition whitespace-nowrap shrink-0 ${
              subTab === t.id
                ? 'bg-civic-800 text-white border-civic-800 shadow-sm'
                : 'bg-white text-ink border-borderwarm hover:bg-civic-50'
            }`}
          >
            {t.icon}
            {t.label}
          </button>
        ))}
      </div>

      {/* Sub-Tab 1: Rules & Temporal Amendment Timelines */}
      {subTab === 'RULES' && (
        <div className="space-y-4">
          <div className="flex flex-wrap gap-2">
            {[
              { id: 'ALL', label: `All (${report.findings.length})` },
              { id: 'ISSUES', label: `Violations / Missing (${report.counts.violations + report.counts.hard_rejects + report.findings.filter(f => f.status === 'MISSING_DOCUMENT').length})` },
              { id: 'CONFLICTS', label: `Amendments Resolved (${report.conflicts_resolved.length})` },
              { id: 'ESCALATE', label: `Officer Review (${report.counts.officer_reviews})` },
              { id: 'PASS', label: `Passed (${report.counts.passed})` },
            ].map((b) => (
              <button
                key={b.id}
                onClick={() => setFilter(b.id as any)}
                className={`px-3 py-1 rounded-full text-xs font-semibold border transition ${
                  filter === b.id ? 'bg-ink text-white border-ink' : 'bg-white text-muted border-borderwarm hover:border-ink'
                }`}
              >
                {b.label}
              </button>
            ))}
          </div>

          <div className="space-y-3">
            {filteredFindings.map((f) => {
              const isOpen = Boolean(expanded[f.rule_id + f.title]);
              return (
                <div key={f.rule_id + f.title} className="gov-card p-5 space-y-2.5">
                  <div className="flex flex-wrap items-start justify-between gap-3">
                    <div className="space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <StatusBadge status={f.status} />
                        <span className="font-mono text-[11px] font-semibold text-muted">{f.rule_id}</span>
                        {f.conflict_id && (
                          <span className="font-mono text-[10.5px] font-bold bg-[#FBF0D9] text-[#8E5700] border border-[#E6CFA0] px-2 py-0.5 rounded">
                            {f.conflict_id}
                          </span>
                        )}
                        {f.recently_amended_by_gazette && (
                          <span className="inline-flex items-center gap-1 font-mono text-[10.5px] font-bold bg-[#FCE8E6] text-[#9E2119] border border-[#E7B3AE] px-2.5 py-0.5 rounded-full">
                            <Sparkles className="w-3 h-3" />
                            RECENTLY UPDATED VIA e-GAZETTE ({f.gazette_go_number})
                          </span>
                        )}
                      </div>
                      <h4 className="font-serif text-lg font-semibold text-ink">{f.title}</h4>
                    </div>
                    {f.official_url && (
                      <a
                        href={f.official_url}
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex items-center gap-1 text-[11px] font-semibold text-civic-800 hover:underline bg-civic-50 border border-borderwarm px-2.5 py-1 rounded-lg"
                      >
                        Official GO PDF <ExternalLink className="w-3 h-3" />
                      </a>
                    )}
                  </div>

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs bg-[#FAF8F1] border border-borderwarm rounded-lg p-3">
                    <div>
                      <span className="font-semibold text-muted uppercase text-[10px]">Statutory Requirement</span>
                      <p className="font-mono text-ink font-semibold mt-0.5">{f.required_value}</p>
                    </div>
                    <div>
                      <span className="font-semibold text-muted uppercase text-[10px]">Proposed / Verified</span>
                      <p className="font-mono text-ink font-semibold mt-0.5">{f.proposed_value}</p>
                    </div>
                  </div>

                  <p className="text-sm text-ink leading-relaxed">{f.explanation}</p>
                  {f.remediation && (
                    <p className="text-xs font-semibold text-civic-800 bg-civic-50 border border-[#C6DEC9] rounded-lg px-3 py-2">
                      Actionable Remediation: {f.remediation}
                    </p>
                  )}

                  <div className="flex flex-wrap items-center justify-between gap-2 pt-1 text-[11px] text-muted">
                    <span className="font-mono">{f.citation}{f.page_ref ? ` • ${f.page_ref}` : ''}</span>
                    {f.amendment_timeline && f.amendment_timeline.length > 0 && (
                      <button
                        onClick={() => toggle(f.rule_id + f.title)}
                        className="inline-flex items-center gap-1 font-semibold text-civic-800 hover:underline"
                      >
                        {isOpen ? 'Hide' : 'View'} Amendment Timeline ({f.amendment_timeline.length})
                        {isOpen ? <ChevronUp className="w-3.5 h-3.5" /> : <ChevronDown className="w-3.5 h-3.5" />}
                      </button>
                    )}
                  </div>

                  {isOpen && f.amendment_timeline && (
                    <div className="mt-2 pt-3 border-t border-borderwarm space-y-2">
                      {f.amendment_timeline.map((step, si) => (
                        <div
                          key={si}
                          className={`p-3 rounded-lg border text-xs flex flex-wrap items-start justify-between gap-2 ${
                            step.status === 'ACTIVE_WINNER'
                              ? 'bg-[#EFF6F1] border-[#9EC6A8]'
                              : 'bg-[#F8F6F1] border-borderwarm opacity-80'
                          }`}
                        >
                          <div>
                            <p className="font-mono font-bold text-ink">
                              {step.year_or_date} — {step.document_title}{' '}
                              <span className={`ml-1.5 px-1.5 py-0.5 rounded text-[9.5px] ${step.status === 'ACTIVE_WINNER' ? 'bg-civic-800 text-white' : 'bg-[#E2DDD0] text-muted'}`}>
                                {step.status === 'ACTIVE_WINNER' ? 'ACTIVE 2026' : 'SUPERSEDED'}
                              </span>
                            </p>
                            <p className="text-muted mt-1">{step.rule_summary}</p>
                          </div>
                          {step.official_url && (
                            <a href={step.official_url} target="_blank" rel="noreferrer" className="text-[11px] font-semibold text-civic-800 inline-flex items-center gap-1 hover:underline">
                              PDF <ExternalLink className="w-3 h-3" />
                            </a>
                          )}
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        </div>
      )}

      {/* Sub-Tab 2: Interactive 2D Setback & Water Buffer Map */}
      {subTab === 'MAP' && <SiteSetbackMap geom={report.visual_geometry} projectTitle={report.project_title} />}

      {/* Sub-Tab 3: Cross-Document Evidence Chain */}
      {subTab === 'XDOC' && (
        <div className="space-y-4">
          {report.cross_doc_audit.map((item) => (
            <div key={item.check_id} className="gov-card p-5 space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <span className="font-mono text-[11px] text-muted">{item.check_id}</span>
                  <h4 className="font-serif text-xl font-semibold text-ink">{item.parameter}</h4>
                </div>
                <StatusBadge status={item.status} />
              </div>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs">
                <div className="p-3 rounded-lg bg-[#FAF8F1] border border-borderwarm">
                  <p className="text-[10px] font-semibold uppercase text-muted">01 • Registered Sale Deed</p>
                  <p className="font-mono text-sm font-bold text-ink mt-1">{item.sale_deed_value}</p>
                </div>
                <div className="p-3 rounded-lg bg-[#FAF8F1] border border-borderwarm">
                  <p className="text-[10px] font-semibold uppercase text-muted">02 • Physical Survey Sketch</p>
                  <p className="font-mono text-sm font-bold text-ink mt-1">{item.survey_plan_value}</p>
                </div>
                <div className="p-3 rounded-lg bg-[#FAF8F1] border border-borderwarm">
                  <p className="text-[10px] font-semibold uppercase text-muted">03 • Architectural Plan</p>
                  <p className="font-mono text-sm font-bold text-ink mt-1">{item.arch_plan_value}</p>
                </div>
              </div>
              <p className="text-xs text-ink">
                <strong>Adopted Statutory Value:</strong> <code className="font-mono bg-civic-50 px-1.5 py-0.5 rounded">{item.adopted_statutory_value}</code> — {item.finding_note}
              </p>
            </div>
          ))}
        </div>
      )}

      {/* Sub-Tab 4: Statutory Fees, Mandatory TDR & 10% Mortgage */}
      {subTab === 'FEES' && (
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-5">
          <div className="lg:col-span-2 gov-card p-4 sm:p-6">
            <h3 className="font-serif text-xl sm:text-2xl font-semibold text-ink mb-4">Statutory Fee Breakdown (INR)</h3>
            <div className="divide-y divide-borderwarm">
              {report.fees_and_mortgage.items.map((fi) => (
                <div key={fi.fee_code} className="py-3.5 flex flex-wrap items-start justify-between gap-3">
                  <div>
                    <p className="text-sm font-semibold text-ink">{fi.label}</p>
                    <p className="text-xs font-mono text-muted mt-0.5">{fi.formula_used}</p>
                    <p className="text-[10.5px] text-muted mt-0.5">{fi.citation}</p>
                  </div>
                  <p className="font-mono text-sm font-bold text-civic-800 whitespace-nowrap">
                    ₹{fi.amount_inr.toLocaleString('en-IN', { maximumFractionDigits: 0 })}
                  </p>
                </div>
              ))}
            </div>
            <div className="mt-4 pt-4 border-t-2 border-civic-800 flex items-center justify-between">
              <span className="font-serif text-xl font-semibold text-ink">Total Estimated Statutory Charges</span>
              <span className="font-mono text-xl font-bold text-civic-800">
                ₹{report.fees_and_mortgage.total_estimated_statutory_charges_inr.toLocaleString('en-IN', { maximumFractionDigits: 0 })}
              </span>
            </div>
          </div>

          <div className="space-y-4">
            <div className="gov-card-warm p-5 space-y-2">
              <p className="text-[10px] font-semibold uppercase tracking-widest text-civic-700">Mandatory High-Rise TDR (G.O.95/2026)</p>
              <p className="font-serif text-3xl font-semibold text-ink">
                {report.fees_and_mortgage.mandatory_tdr_total_sqm.toFixed(1)} <span className="text-base font-normal text-muted">sq.m</span>
              </p>
              <p className="text-xs text-muted">
                50% at Building Permit: <strong className="font-mono text-ink">{report.fees_and_mortgage.mandatory_tdr_at_permit_sqm.toFixed(1)} sq.m</strong>
                <br />
                50% prior to OC: <strong className="font-mono text-ink">{report.fees_and_mortgage.mandatory_tdr_before_oc_sqm.toFixed(1)} sq.m</strong>
              </p>
            </div>
            <div className="gov-card p-5 space-y-2 text-xs">
              <p className="text-[10px] font-semibold uppercase tracking-widest text-civic-700">10% Mortgage &amp; Permit Validity</p>
              <p className="text-ink leading-relaxed">{report.fees_and_mortgage.mortgage_rule_note}</p>
              <p className="text-muted pt-2 border-t border-borderwarm">
                <strong>Validity:</strong> {report.fees_and_mortgage.permit_validity_years} Years (Commence within 6 months)
              </p>
              <p className="text-muted"><strong>OC Track:</strong> {report.fees_and_mortgage.oc_category}</p>
            </div>
          </div>
        </div>
      )}

      {/* Sub-Tab 5: Dynamic 25-Document Checklist */}
      {subTab === 'DOCS' && (
        <div className="gov-card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse text-xs">
              <thead className="bg-[#FAF8F1] border-b border-borderwarm text-[10.5px] uppercase tracking-wider text-muted">
                <tr>
                  <th className="px-4 py-3">Code</th>
                  <th className="px-4 py-3">Document / NOC</th>
                  <th className="px-4 py-3">Trigger Reason</th>
                  <th className="px-4 py-3">SLA</th>
                  <th className="px-4 py-3">Status</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-borderwarm">
                {report.document_checklist.map((d) => (
                  <tr key={d.doc_code} className="hover:bg-[#FAF8F1]/60">
                    <td className="px-4 py-3 font-mono font-semibold text-muted whitespace-nowrap">{d.doc_code}</td>
                    <td className="px-4 py-3">
                      <p className="font-semibold text-ink">{d.document_name}</p>
                      <p className="text-[10.5px] text-muted">{d.group}</p>
                    </td>
                    <td className="px-4 py-3 text-muted">{d.trigger_reason}</td>
                    <td className="px-4 py-3 font-mono text-muted whitespace-nowrap">{d.sla_days || '—'}</td>
                    <td className="px-4 py-3">
                      <StatusBadge
                        status={d.uploaded ? 'PASS' : d.mandatory ? 'MISSING_DOCUMENT' : 'PASS'}
                        label={d.uploaded ? 'VERIFIED' : d.mandatory ? 'REQUIRED' : 'OPTIONAL'}
                      />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};
