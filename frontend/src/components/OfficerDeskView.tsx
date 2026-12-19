import React, { useEffect, useState } from 'react';
import { CheckCircle2, RefreshCw, Scale } from 'lucide-react';
import { fetchOfficerCases, submitOfficerDecision } from '../api';
import type { OfficerCase } from '../types';
import { StatusBadge } from './StatusBadge';

export const OfficerDeskView: React.FC = () => {
  const [cases, setCases] = useState<OfficerCase[]>([]);
  const [loading, setLoading] = useState(true);
  const [remarksMap, setRemarksMap] = useState<Record<string, string>>({});
  const [savingKey, setSavingKey] = useState<string | null>(null);

  const load = async () => {
    setLoading(true);
    try {
      const data = await fetchOfficerCases();
      setCases(data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const decide = async (
    reportId: string,
    escCode: string,
    decision: 'APPROVED_WITH_CONDITIONS' | 'FIELD_INSPECTION_ORDERED' | 'REJECTED'
  ) => {
    const key = `${reportId}:${escCode}`;
    setSavingKey(key);
    try {
      await submitOfficerDecision(reportId, {
        escalation_code: escCode,
        decision,
        officer_name: 'Sri R. Venkateshwarlu, ACP (Town Planning)',
        remarks: remarksMap[key] || `Recorded ${decision.replace(/_/g, ' ')} after statutory evidence review.`,
      });
      await load();
    } finally {
      setSavingKey(null);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex flex-wrap items-end justify-between gap-3">
        <div>
          <p className="text-[11px] font-semibold uppercase tracking-widest text-civic-700">
            Step 05 • Statutory Discretion &amp; Edge-Case Escalation Queue (`ESC-01` – `ESC-25`)
          </p>
          <h2 className="font-serif text-3xl font-medium text-ink">Government Officer Review Desk</h2>
        </div>
        <button onClick={load} className="btn-outline-civic px-4 py-2 text-xs inline-flex items-center gap-1.5">
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
          Refresh Queue
        </button>
      </div>

      {cases.length === 0 ? (
        <div className="gov-card p-8 text-center text-sm text-muted">
          No escalated officer review cases found. Run preset <strong>10 • Khajaguda Data Center</strong> to generate an escalated dossier.
        </div>
      ) : (
        <div className="space-y-5">
          {cases.map((c) => (
            <div key={c.report_id} className="gov-card p-6 space-y-4">
              <div className="flex flex-wrap items-start justify-between gap-3 border-b border-borderwarm pb-3">
                <div>
                  <span className="font-mono text-xs text-muted">{c.report_id} • {c.generated_at}</span>
                  <h3 className="font-serif text-2xl font-semibold text-ink">{c.project_title}</h3>
                  <p className="text-xs text-muted mt-0.5">
                    Applicant: <strong>{c.applicant_name}</strong> • Routed Authority: <strong>{c.sanctioning_authority}</strong>
                  </p>
                </div>
                <StatusBadge status={c.overall_verdict} />
              </div>

              <div className="space-y-3">
                {c.escalations.map((e) => {
                  const key = `${c.report_id}:${e.escalation_code}`;
                  return (
                    <div key={key} className="p-4 rounded-xl bg-[#FAF8F1] border border-borderwarm space-y-2.5">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <Scale className="w-4 h-4 text-[#1F4470]" />
                          <span className="font-mono text-xs font-bold text-[#1F4470]">{e.escalation_code}</span>
                          <span className="text-sm font-semibold text-ink">{e.title}</span>
                        </div>
                        <StatusBadge status={e.officer_decision} />
                      </div>
                      <p className="text-xs text-ink leading-relaxed">{e.statutory_reason}</p>
                      <p className="text-[11px] font-mono text-muted">
                        <strong>Routing To:</strong> {e.routing_authority} &nbsp;|&nbsp; <strong>Evidence:</strong> {e.evidence_summary}
                      </p>

                      {e.officer_decision !== 'PENDING' && e.decided_by ? (
                        <div className="p-2.5 rounded-lg bg-[#EFF6F1] border border-[#B8D7C2] text-xs text-[#1E5631] flex items-start gap-2">
                          <CheckCircle2 className="w-4 h-4 shrink-0 mt-0.5" />
                          <div>
                            <strong>{e.decided_by}</strong> ({e.decided_at}): {e.officer_remarks}
                          </div>
                        </div>
                      ) : (
                        <div className="flex flex-col md:flex-row gap-2 pt-1">
                          <input
                            className="gov-input flex-1 text-xs"
                            placeholder="Enter officer's statutory remarks / site inspection instructions..."
                            value={remarksMap[key] || ''}
                            onChange={(ev) => setRemarksMap({ ...remarksMap, [key]: ev.target.value })}
                          />
                          <div className="flex gap-1.5">
                            <button
                              disabled={savingKey === key}
                              onClick={() => decide(c.report_id, e.escalation_code, 'APPROVED_WITH_CONDITIONS')}
                              className="px-3 py-1.5 rounded-lg text-[11px] font-semibold bg-[#1E5631] text-white hover:opacity-90"
                            >
                              Approve Variance
                            </button>
                            <button
                              disabled={savingKey === key}
                              onClick={() => decide(c.report_id, e.escalation_code, 'FIELD_INSPECTION_ORDERED')}
                              className="px-3 py-1.5 rounded-lg text-[11px] font-semibold bg-[#1F4470] text-white hover:opacity-90"
                            >
                              Order Survey
                            </button>
                            <button
                              disabled={savingKey === key}
                              onClick={() => decide(c.report_id, e.escalation_code, 'REJECTED')}
                              className="px-3 py-1.5 rounded-lg text-[11px] font-semibold bg-[#A6261E] text-white hover:opacity-90"
                            >
                              Reject
                            </button>
                          </div>
                        </div>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
