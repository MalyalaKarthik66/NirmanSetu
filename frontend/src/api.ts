import type { ChatMessage, ChatSourceCitation, ComplianceReport, OfficerCase, PresetSummary } from './types';

const BASE = '/api';

export async function fetchHealth() {
  const r = await fetch(`${BASE}/health`);
  if (!r.ok) throw new Error('Backend unreachable');
  return r.json();
}

export interface GovNewsItem {
  id: string;
  category: string;
  headline: string;
  summary: string;
  word_count: number;
  department: string;
  go_ref: string;
  pdf_url?: string;
  published_date: string;
  location_tag: string;
  image_url: string;
  impact_takeaway: string;
  is_breaking: boolean;
  is_live_gazette?: boolean;
}

export async function fetchGovNews(category = 'ALL'): Promise<{ total: number; categories: string[]; items: GovNewsItem[] }> {
  const r = await fetch(`${BASE}/news?category=${encodeURIComponent(category)}`);
  if (!r.ok) throw new Error('Failed to load government news feed');
  return r.json();
}

export async function fetchPresets(): Promise<PresetSummary[]> {
  const r = await fetch(`${BASE}/presets`);
  if (!r.ok) throw new Error('Failed to load presets');
  const data = await r.json();
  return data.presets || [];
}

export async function fetchPresetDetail(presetId: string) {
  const r = await fetch(`${BASE}/presets/${presetId}`);
  if (!r.ok) throw new Error('Preset not found');
  return r.json();
}

export async function uploadAndExtractPdfs(files: File[]) {
  const fd = new FormData();
  for (const f of files) {
    fd.append('files', f);
  }
  const r = await fetch(`${BASE}/extract`, {
    method: 'POST',
    body: fd,
  });
  if (!r.ok) {
    const err = await r.text();
    throw new Error(err || 'Extraction failed');
  }
  return r.json();
}

export async function evaluateCompliance(payload: any): Promise<ComplianceReport> {
  const r = await fetch(`${BASE}/evaluate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!r.ok) {
    const err = await r.text();
    throw new Error(err || 'Evaluation failed');
  }
  return r.json();
}

export async function fetchSavedReports() {
  const r = await fetch(`${BASE}/reports`);
  if (!r.ok) return [];
  const data = await r.json();
  return data.reports || [];
}

export async function fetchReportById(reportId: string): Promise<ComplianceReport> {
  const r = await fetch(`${BASE}/reports/${reportId}`);
  if (!r.ok) throw new Error('Report not found');
  return r.json();
}

export async function sendRagChat(
  question: string,
  reportId: string | undefined,
  history: ChatMessage[]
): Promise<{ answer_markdown: string; citations: ChatSourceCitation[]; used_gemini: boolean }> {
  const r = await fetch(`${BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question,
      report_id: reportId,
      history: history.map((h) => ({ role: h.role, content: h.content })),
    }),
  });
  if (!r.ok) throw new Error('Chat request failed');
  return r.json();
}

export async function fetchOfficerCases(): Promise<OfficerCase[]> {
  const r = await fetch(`${BASE}/officer/cases`);
  if (!r.ok) return [];
  const data = await r.json();
  return data.cases || [];
}

export async function submitOfficerDecision(
  reportId: string,
  body: {
    escalation_code: string;
    decision: 'APPROVED_WITH_CONDITIONS' | 'FIELD_INSPECTION_ORDERED' | 'REJECTED';
    officer_name: string;
    remarks: string;
  }
) {
  const r = await fetch(`${BASE}/officer/cases/${reportId}/decision`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
  if (!r.ok) throw new Error('Failed to record decision');
  return r.json();
}

export function getDossierPdfUrl(reportId: string): string {
  return `${BASE}/report/${reportId}/pdf`;
}
