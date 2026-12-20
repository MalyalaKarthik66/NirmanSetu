import { API_BASE, GAZETTE_URL, PORTAL_URL } from './siteConfig';
import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertCircle,
  ArrowUpRight,
  CheckCircle2,
  Edit3,
  ExternalLink,
  FileText,
  FlaskConical,
  Globe,
  Loader2,
  PowerOff,
  Radio,
  RefreshCw,
  Sparkles,
  Terminal,
  UploadCloud,
} from 'lucide-react';

interface MatrixItem {
  parameter_key: string;
  domain: string;
  parameter_label: string;
  rule_clause: string;
  governing_go: string;
  baseline_value: number;
  current_active_value: number;
  min_realistic: number;
  max_realistic: number;
  recommended_sim_value: number;
  step: number;
  unit: string;
  impacted_case: string;
  hint: string;
  active_go_number: string;
  active_pdf_url?: string | null;
  is_amended_live: boolean;
}

interface Phase2CaseInfo {
  case_id: string;
  folder: string;
  short_label: string;
  baseline_verdict: string;
  post_amendment_verdict: string;
  target_parameters: { key: string; from: number; to: number; unit: string }[];
  why_it_flips: string;
  project_title: string;
  locality: string;
  plot_area_sqm: number;
  height_m: number;
}

export const RegulatoryLabApp: React.FC = () => {
  const [labState, setLabState] = useState<any>(null);
  const [selectedDomain, setSelectedDomain] = useState<string>('ALL');
  const [editingKeys, setEditingKeys] = useState<Record<string, boolean>>({});
  const [stagedEdits, setStagedEdits] = useState<Record<string, number>>({});
  const [customGoNo, setCustomGoNo] = useState<string>('');
  const [busyAction, setBusyAction] = useState<string | null>(null);
  const [bannerMsg, setBannerMsg] = useState<{ type: 'ok' | 'err'; text: string } | null>(null);

  const [operatorKey, setOperatorKey] = useState('');
  const operatorHeaders = { 'X-Operator-Key': operatorKey };

  const fetchState = async () => {
    const r = await fetch(`${API_BASE}/lab/state`);
    if (!r.ok) throw new Error('Backend unreachable');
    const data = await r.json();
    setLabState(data);
    return data;
  };

  useEffect(() => {
    fetchState().catch((e) => setBannerMsg({ type: 'err', text: e.message }));
  }, []);

  const domains: string[] = useMemo(() => {
    if (!labState?.matrices) return [];
    return Array.from(new Set(labState.matrices.map((m: MatrixItem) => m.domain)));
  }, [labState]);

  const visibleMatrices: MatrixItem[] = useMemo(() => {
    if (!labState?.matrices) return [];
    return labState.matrices.filter((m: MatrixItem) => selectedDomain === 'ALL' || m.domain === selectedDomain);
  }, [labState, selectedDomain]);

  const pendingChangedCount = useMemo(() => {
    if (!labState?.matrices) return 0;
    return Object.entries(stagedEdits).filter(([k, val]) => {
      const item = labState.matrices.find((m: MatrixItem) => m.parameter_key === k);
      return item && Math.abs(Number(val) - Number(item.current_active_value)) > 1e-5;
    }).length;
  }, [stagedEdits, labState]);

  const handleConnect = async () => {
    setBusyAction('connect');
    setBannerMsg(null);
    try {
      const r = await fetch(`${API_BASE}/lab/connect`, { method: 'POST', headers: operatorHeaders });
      if (!r.ok) throw new Error((await r.json().catch(() => null))?.detail || 'The Gazette request failed.');
      const data = await r.json();
      setLabState(data);
      setBannerMsg({
        type: 'ok',
        text: 'Connected to the demonstration Gazette and loaded the current rule cards.',
      });
    } catch (e: any) {
      setBannerMsg({ type: 'err', text: e.message || 'Failed to connect Gazette portal' });
    } finally {
      setBusyAction(null);
    }
  };

  const handlePublishAndSync = async () => {
    if (pendingChangedCount === 0) {
      setBannerMsg({
        type: 'err',
        text: 'Edit at least 1–3 matrix values below (or click "Stage Edits" on a Phase-2 Scenario card) before publishing a Gazette G.O.',
      });
      return;
    }
    setBusyAction('publish');
    setBannerMsg(null);
    try {
      const updates: Record<string, number> = {};
      for (const [k, val] of Object.entries(stagedEdits)) {
        const item = labState.matrices.find((m: MatrixItem) => m.parameter_key === k);
        if (item && Math.abs(Number(val) - Number(item.current_active_value)) > 1e-5) {
          updates[k] = Number(val);
        }
      }
      const r = await fetch(`${API_BASE}/lab/publish-and-sync`, {
        method: 'POST',
        headers: { ...operatorHeaders, 'Content-Type': 'application/json' },
        body: JSON.stringify({
          updates,
          custom_go_number: customGoNo.trim() || null,
        }),
      });
      if (!r.ok) throw new Error((await r.json().catch(() => null))?.detail || 'The Gazette request failed.');
      const data = await r.json();
      setLabState(data);
      setStagedEdits({});
      setEditingKeys({});
      setCustomGoNo('');
      const newestGo = data.scraped_orders?.[0]?.go_number || 'New G.O.';
      setBannerMsg({
        type: 'ok',
        text: `Published and synced the simulated order ${newestGo}. Rerun the same case in the Citizen Portal to see how the amended thresholds affect the verdict.`,
      });
    } catch (e: any) {
      setBannerMsg({ type: 'err', text: e.message || 'Publish & sync failed' });
    } finally {
      setBusyAction(null);
    }
  };

  const handleReset = async () => {
    setBusyAction('reset');
    setBannerMsg(null);
    try {
      const r = await fetch(`${API_BASE}/lab/reset`, { method: 'POST', headers: operatorHeaders });
      if (!r.ok) throw new Error((await r.json().catch(() => null))?.detail || 'The Gazette request failed.');
      const data = await r.json();
      setLabState(data);
      setStagedEdits({});
      setEditingKeys({});
      setBannerMsg({
        type: 'ok',
        text: 'Reset the demonstration Gazette and restored the Citizen Portal to Phase 1 rules.',
      });
    } catch (e: any) {
      setBannerMsg({ type: 'err', text: e.message || 'Reset failed' });
    } finally {
      setBusyAction(null);
    }
  };

  const stageScenario = (c: Phase2CaseInfo) => {
    const nextEdits = { ...stagedEdits };
    const nextOpen = { ...editingKeys };
    for (const tp of c.target_parameters) {
      nextEdits[tp.key] = tp.to;
      nextOpen[tp.key] = true;
    }
    setStagedEdits(nextEdits);
    setEditingKeys(nextOpen);
    setSelectedDomain('ALL');
    setBannerMsg({
      type: 'ok',
      text: `Staged ${c.target_parameters.length} realistic policy amendment(s) for ${c.short_label}. Review the highlighted boxes below and click "2. Publish Demo Order & Sync Gazette"!`,
    });
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#F4F3EC] text-ink">
      {/* Top Regulatory Lab Header */}
      <header className="sticky top-0 z-30 bg-[#14261E] text-white border-b border-[#2A4F3D] shadow-md">
        <div className="max-w-7xl mx-auto px-3.5 sm:px-6 min-h-[64px] py-2.5 flex flex-wrap items-center justify-between gap-2.5 sm:gap-3">
          <div className="flex items-center gap-2.5 sm:gap-3 min-w-0">
            <div className="w-9 h-9 sm:w-10 sm:h-10 rounded-xl bg-[#2A4F3D] border border-[#3B6A53] flex items-center justify-center shrink-0">
              <FlaskConical className="w-5 h-5 text-[#A7F3D0]" />
            </div>
            <div className="min-w-0">
              <div className="flex flex-wrap items-center gap-1.5 sm:gap-2">
                <span className="font-serif text-lg sm:text-xl font-semibold tracking-tight">NirmanSetu Regulatory Lab</span>
                <span className="text-[10px] font-mono uppercase px-2 py-0.5 rounded bg-[#2A4F3D] text-[#D1FAE5] border border-[#3B6A53] hidden sm:inline">
                  Phase 2 Autonomous Policy &amp; Scraper Console
                </span>
              </div>
              <p className="text-[11px] text-[#B7D4C3] truncate sm:whitespace-normal">
                Publish simulated Gazette orders and see how they change building-plan checks.
              </p>
            </div>
          </div>

          <div className="flex flex-wrap items-center gap-2 w-full sm:w-auto">
            <span
              className={`inline-flex items-center gap-1.5 px-2.5 sm:px-3 py-1 rounded-full text-[11px] sm:text-xs font-semibold border ${
                labState?.connected
                  ? 'bg-[#064E3B] text-[#A7F3D0] border-[#10B981]'
                  : 'bg-[#27272A] text-[#D4D4D8] border-[#52525B]'
              }`}
            >
              <Radio className={`w-3.5 h-3.5 ${labState?.connected ? 'animate-pulse text-[#34D399]' : ''}`} />
              {labState?.connected ? 'Gazette Link ACTIVE' : 'Gazette Disconnected'}
            </span>
            <a
              href={GAZETTE_URL}
              target="_blank"
              rel="noreferrer"
              className="px-2.5 sm:px-3 py-1.5 rounded-lg text-xs font-semibold bg-[#1E3A5F] hover:bg-[#274C7B] text-white border border-[#3B689B] inline-flex items-center gap-1.5 transition"
            >
              <Globe className="w-3.5 h-3.5" />
              e-Gazette
              <ArrowUpRight className="w-3.5 h-3.5" />
            </a>
            <a
              href={PORTAL_URL}
              target="_blank"
              rel="noreferrer"
              className="px-2.5 sm:px-3 py-1.5 rounded-lg text-xs font-semibold bg-white text-[#14261E] hover:bg-[#E4F0E8] inline-flex items-center gap-1.5 transition"
            >
              Citizen Portal
              <ArrowUpRight className="w-3.5 h-3.5" />
            </a>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-7xl w-full mx-auto px-3.5 sm:px-6 py-5 sm:py-7 space-y-6 sm:space-y-7">
        {labState?.operator_key_required && (
          <label className="gov-card flex flex-wrap items-center gap-3 p-4 text-sm font-semibold">
            Lab access key
            <input
              className="gov-input max-w-xs"
              type="password"
              autoComplete="off"
              value={operatorKey}
              onChange={(event) => setOperatorKey(event.target.value)}
            />
          </label>
        )}
        {/* Explicit 4-Step End-to-End Demo Workflow Guide & Master Action Controls */}
        <section className="gov-card p-4 sm:p-6 space-y-5">
          <div className="flex flex-wrap items-start justify-between gap-3 sm:gap-4 border-b border-borderwarm pb-4">
            <div>
              <p className="text-[11px] font-semibold uppercase tracking-widest text-civic-700">
                Phase 2 Autonomous Regulatory Intelligence Architecture
              </p>
              <h1 className="font-serif text-2xl sm:text-3xl font-semibold text-ink mt-0.5">
                End-to-End Live Gazette Web-Scraping &amp; Rule-Card Mutation Flow
              </h1>
            </div>
            <button onClick={() => fetchState()} className="btn-outline-civic px-3 py-1.5 text-xs inline-flex items-center gap-1.5">
              <RefreshCw className="w-3.5 h-3.5" />
              Refresh State
            </button>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-4 gap-3.5 text-xs">
            <div className="p-4 rounded-xl bg-[#FAF8F1] border border-borderwarm space-y-1.5">
              <span className="font-mono text-[10.5px] font-bold px-2 py-0.5 rounded bg-civic-800 text-white">STEP 1 • BASELINE</span>
              <p className="font-semibold text-ink text-sm pt-1">Connect e-Gazette Feed</p>
              <p className="text-muted leading-relaxed">
                Click <strong>1. Connect &amp; Scrape</strong> to load the Gazette rule cards. Run a Phase 2 sample case in the Citizen Portal to establish a baseline.
              </p>
            </div>
            <div className="p-4 rounded-xl bg-[#FAF8F1] border border-borderwarm space-y-1.5">
              <span className="font-mono text-[10.5px] font-bold px-2 py-0.5 rounded bg-[#8E5700] text-white">STEP 2 • EDIT MATRICES</span>
              <p className="font-semibold text-ink text-sm pt-1">Modify 2–3 G.O. Values</p>
              <p className="text-muted leading-relaxed">
                Click <strong>Edit</strong> on any matrix card (or stage a scenario below) and enter new thresholds within the highlighted <strong>Realistic Policy Range</strong>.
              </p>
            </div>
            <div className="p-4 rounded-xl bg-[#FAF8F1] border border-borderwarm space-y-1.5">
              <span className="font-mono text-[10.5px] font-bold px-2 py-0.5 rounded bg-[#1F4470] text-white">STEP 3 • PUBLISH &amp; SCRAPE</span>
              <p className="font-semibold text-ink text-sm pt-1">Publish G.O. PDF &amp; AI Sync</p>
              <p className="text-muted leading-relaxed">
                Publishes a simulated order, extracts its rules, and updates the rule cards. Rerun the same case in the Citizen Portal to see the effect.
              </p>
            </div>
            <div className="p-4 rounded-xl bg-[#FAF8F1] border border-borderwarm space-y-1.5">
              <span className="font-mono text-[10.5px] font-bold px-2 py-0.5 rounded bg-[#861812] text-white">STEP 4 • STOP &amp; RESET</span>
              <p className="font-semibold text-ink text-sm pt-1">Disconnect &amp; Restore</p>
              <p className="text-muted leading-relaxed">
                Click <strong>3. Stop Lab &amp; Reset</strong> anytime to wipe sandbox Gazette amendments and restore NirmanSetu 100% to static statutory rules.
              </p>
            </div>
          </div>

          {/* Primary Action Bar */}
          <div className="flex flex-col lg:flex-row lg:flex-wrap lg:items-center justify-between gap-3 pt-2 bg-[#EFF5F0] border border-[#C3DBC9] rounded-xl p-3.5 sm:p-4">
            <div className="flex flex-col sm:flex-row sm:flex-wrap sm:items-center gap-2.5 w-full lg:w-auto">
              <button
                onClick={handleConnect}
                disabled={busyAction !== null}
                className="btn-civic w-full sm:w-auto justify-center px-4 py-2.5 text-xs inline-flex items-center gap-2"
              >
                {busyAction === 'connect' ? <Loader2 className="w-4 h-4 animate-spin" /> : <Radio className="w-4 h-4" />}
                1. Connect &amp; Scrape Telangana e-Gazette
              </button>

              <div className="flex flex-col sm:flex-row sm:items-center gap-2 bg-white border border-borderwarm rounded-lg p-1.5 sm:px-2.5 sm:py-1 w-full sm:w-auto">
                <input
                  value={customGoNo}
                  onChange={(e) => setCustomGoNo(e.target.value)}
                  placeholder="Auto G.O. No. (e.g. G.O.Ms.No. 108)"
                  className="text-xs bg-transparent focus:outline-none w-full sm:w-52 px-1 py-1 font-mono"
                />
                <button
                  onClick={handlePublishAndSync}
                  disabled={busyAction !== null}
                  className="w-full sm:w-auto justify-center px-4 py-2 sm:py-1.5 rounded-md text-xs font-semibold bg-[#1F4470] hover:bg-[#173558] text-white inline-flex items-center gap-1.5 transition"
                >
                  {busyAction === 'publish' ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <UploadCloud className="w-3.5 h-3.5" />}
                  2. Publish &amp; Sync ({pendingChangedCount} edited)
                </button>
              </div>
            </div>

            <button
              onClick={handleReset}
              disabled={busyAction !== null}
              className="w-full lg:w-auto justify-center px-4 py-2.5 rounded-lg text-xs font-semibold bg-[#FBE7E5] hover:bg-[#F6D3CF] text-[#861812] border border-[#DFACA7] inline-flex items-center gap-1.5 transition"
            >
              {busyAction === 'reset' ? <Loader2 className="w-4 h-4 animate-spin" /> : <PowerOff className="w-4 h-4" />}
              3. Stop Lab &amp; Reset All Rules
            </button>
          </div>

          {bannerMsg && (
            <div
              className={`p-3.5 rounded-xl border text-xs font-medium flex items-start gap-2.5 ${
                bannerMsg.type === 'ok'
                  ? 'bg-[#EFF6F1] border-[#9EC6A8] text-[#1E5631]'
                  : 'bg-[#FBE7E5] border-[#E8BCB8] text-[#A6261E]'
              }`}
            >
              {bannerMsg.type === 'ok' ? <CheckCircle2 className="w-4 h-4 shrink-0 mt-0.5" /> : <AlertCircle className="w-4 h-4 shrink-0 mt-0.5" />}
              <span>{bannerMsg.text}</span>
            </div>
          )}
        </section>

        {/* 4 Dedicated Phase-2 Before-PASS / After-FAIL Multi-PDF Test Cases */}
        <section className="space-y-3">
          <div className="flex flex-wrap items-end justify-between gap-2">
            <div>
              <p className="text-[11px] font-semibold uppercase tracking-widest text-civic-700">
                Dedicated Before/After PDF Bundles (`phase2_test_inputs/\`)
              </p>
              <h2 className="font-serif text-2xl font-semibold text-ink">
                4 Phase-2 Workflow Test Cases (PASS Before &rarr; FAIL After Gazette Amendment)
              </h2>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {(labState?.phase2_cases || []).map((c: Phase2CaseInfo) => (
              <div key={c.case_id} className="gov-card p-5 flex flex-col justify-between space-y-3">
                <div className="space-y-2">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-mono text-[11px] font-bold text-civic-800 bg-civic-50 border border-borderwarm px-2 py-0.5 rounded break-all max-w-full">
                      phase2_test_inputs/{c.folder}
                    </span>
                    <div className="flex items-center gap-1.5 text-[10.5px] font-bold">
                      <span className="px-2 py-0.5 rounded bg-[#E4F0E8] text-[#1E5631]">BEFORE: PASS</span>
                      <span>&rarr;</span>
                      <span className="px-2 py-0.5 rounded bg-[#FBE7E5] text-[#A6261E]">AFTER: REJECT</span>
                    </div>
                  </div>
                  <h3 className="font-serif text-lg font-semibold text-ink">{c.short_label}</h3>
                  <p className="text-xs text-muted leading-relaxed">{c.why_it_flips}</p>
                  <div className="flex flex-wrap gap-1.5 pt-1">
                    {c.target_parameters.map((tp) => (
                      <span key={tp.key} className="font-mono text-[10.5px] bg-[#FAF8F1] border border-borderwarm px-2 py-0.5 rounded text-ink">
                        {tp.key}: <strong>{tp.from}{tp.unit} &rarr; {tp.to}{tp.unit}</strong>
                      </span>
                    ))}
                  </div>
                </div>
                <div className="pt-2 border-t border-borderwarm flex justify-end">
                  <button
                    onClick={() => stageScenario(c)}
                    className="btn-outline-civic px-3.5 py-1.5 text-xs inline-flex items-center gap-1.5"
                  >
                    <Sparkles className="w-3.5 h-3.5 text-civic-700" />
                    Stage Recommended Matrix Edits Below
                  </button>
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* 18 Editable Statutory G.O. Matrices with Highlighted Realistic Policy Ranges */}
        <section className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div>
              <p className="text-[11px] font-semibold uppercase tracking-widest text-civic-700">
                18 Statutory Parameters Across 6 Telangana G.O. Domains
              </p>
              <h2 className="font-serif text-2xl font-semibold text-ink">
                Statutory Rule Matrices &amp; Guardrailed Policy Editor
              </h2>
            </div>
            <select
              value={selectedDomain}
              onChange={(e) => setSelectedDomain(e.target.value)}
              className="gov-input w-full sm:w-auto sm:min-w-[270px] text-xs font-semibold"
            >
              <option value="ALL">Show All 6 Regulatory G.O. Domains (18 Norms)</option>
              {domains.map((d) => (
                <option key={d} value={d}>{d}</option>
              ))}
            </select>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {visibleMatrices.map((m) => {
              const isEditing = Boolean(editingKeys[m.parameter_key]);
              const val = stagedEdits[m.parameter_key] !== undefined ? stagedEdits[m.parameter_key] : m.current_active_value;
              const isStaged = Math.abs(Number(val) - Number(m.current_active_value)) > 1e-5;
              const outOfRange = Number(val) < m.min_realistic || Number(val) > m.max_realistic;

              return (
                <div
                  key={m.parameter_key}
                  className={`gov-card p-5 space-y-3 transition ${
                    isStaged
                      ? 'border-2 border-[#1F4470] bg-[#F6F9FC]'
                      : m.is_amended_live
                      ? 'border-[#E6CFA0] bg-[#FFFDF7]'
                      : ''
                  }`}
                >
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <span className="text-[10px] font-semibold uppercase tracking-wider text-civic-700">{m.domain}</span>
                      <h4 className="font-serif text-lg font-semibold text-ink leading-snug mt-0.5">{m.parameter_label}</h4>
                      <p className="font-mono text-[10.5px] text-muted mt-0.5">
                        {m.rule_clause} • Key: <code>{m.parameter_key}</code>
                      </p>
                    </div>
                    <button
                      onClick={() => {
                        setEditingKeys((prev) => ({ ...prev, [m.parameter_key]: !prev[m.parameter_key] }));
                        if (stagedEdits[m.parameter_key] === undefined) {
                          setStagedEdits((prev) => ({ ...prev, [m.parameter_key]: m.current_active_value }));
                        }
                      }}
                      className="btn-outline-civic px-2.5 py-1 text-xs inline-flex items-center gap-1 shrink-0"
                    >
                      <Edit3 className="w-3 h-3" />
                      {isEditing ? 'Done' : 'Edit'}
                    </button>
                  </div>

                  {/* Current Active vs Baseline Strip */}
                  <div className="grid grid-cols-3 gap-2 bg-[#FAF8F1] border border-borderwarm rounded-lg p-2.5 text-xs">
                    <div>
                      <span className="text-[10px] uppercase text-muted font-semibold">Baseline 2026</span>
                      <p className="font-mono font-bold text-ink mt-0.5">
                        {m.baseline_value} {m.unit}
                      </p>
                    </div>
                    <div>
                      <span className="text-[10px] uppercase text-muted font-semibold">Active in Engine</span>
                      <p className={`font-mono font-bold mt-0.5 ${m.is_amended_live ? 'text-[#A6261E]' : 'text-civic-800'}`}>
                        {m.current_active_value} {m.unit} {m.is_amended_live ? '★' : ''}
                      </p>
                    </div>
                    <div>
                      <span className="text-[10px] uppercase text-muted font-semibold">Realistic Range</span>
                      <p className="font-mono font-bold text-[#1F4470] mt-0.5">
                        {m.min_realistic} – {m.max_realistic} {m.unit}
                      </p>
                    </div>
                  </div>

                  {/* Highlighted Guardrailed Edit Box */}
                  {isEditing && (
                    <div className="p-3.5 rounded-xl bg-[#EEF4FB] border border-[#B7CCE5] space-y-2">
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <span className="text-[11px] font-bold text-[#1F4470]">
                          Significant Realistic Policy Range: {m.min_realistic} {m.unit} to {m.max_realistic} {m.unit}
                        </span>
                        <button
                          type="button"
                          onClick={() => setStagedEdits((prev) => ({ ...prev, [m.parameter_key]: m.recommended_sim_value }))}
                          className="text-[10.5px] font-mono font-bold bg-white border border-[#96B5D9] text-[#1F4470] px-2 py-0.5 rounded hover:bg-[#E1ECF8]"
                        >
                          Use Suggested: {m.recommended_sim_value} {m.unit}
                        </button>
                      </div>
                      <div className="flex items-center gap-2">
                        <input
                          type="number"
                          step={m.step}
                          value={val}
                          onChange={(e) => setStagedEdits((prev) => ({ ...prev, [m.parameter_key]: Number(e.target.value) }))}
                          className="gov-input font-mono font-bold text-sm"
                        />
                        <span className="font-mono text-xs font-semibold text-muted shrink-0">{m.unit}</span>
                      </div>
                      {outOfRange && (
                        <p className="text-[11px] font-semibold text-[#A6261E]">
                          Note: Value lies outside recommended realistic policy window ({m.min_realistic}–{m.max_realistic} {m.unit}).
                        </p>
                      )}
                    </div>
                  )}

                  <p className="text-xs text-muted leading-relaxed">
                    <strong className="text-ink">Impact:</strong> {m.hint} <span className="font-mono text-[11px]">({m.impacted_case})</span>
                  </p>

                  <div className="flex items-center justify-between text-[11px] text-muted pt-1 border-t border-borderwarm/70">
                    <span className="font-mono truncate">{m.active_go_number}</span>
                    {m.active_pdf_url && (
                      <a
                        href={m.active_pdf_url}
                        target="_blank"
                        rel="noreferrer"
                        className="text-civic-800 font-semibold inline-flex items-center gap-1 hover:underline shrink-0"
                      >
                        Gazette G.O. PDF <ExternalLink className="w-3 h-3" />
                      </a>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </section>

        {/* Bottom Split: Scraped Official Gazette Orders + Live 2-Layer Scraper Console */}
        <section className="grid grid-cols-1 lg:grid-cols-2 gap-5">
          <div className="gov-card p-5 space-y-3">
            <div className="flex items-center justify-between border-b border-borderwarm pb-2.5">
              <div className="flex items-center gap-2">
                <FileText className="w-4 h-4 text-civic-800" />
                <h3 className="font-serif text-xl font-semibold text-ink">
                  Scraped Telangana e-Gazette G.O.s ({labState?.scraped_orders?.length || 0})
                </h3>
              </div>
              <a
                href={GAZETTE_URL}
                target="_blank"
                rel="noreferrer"
                className="text-xs font-semibold text-civic-800 inline-flex items-center gap-1 hover:underline"
              >
                View Gov Website <ExternalLink className="w-3 h-3" />
              </a>
            </div>

            {(!labState?.scraped_orders || labState.scraped_orders.length === 0) ? (
              <p className="text-xs text-muted py-4">
                Click <strong>1. Connect &amp; Scrape</strong> to load PDFs from the demonstration Gazette.
              </p>
            ) : (
              <div className="space-y-2.5 max-h-[320px] overflow-y-auto pr-1">
                {labState.scraped_orders.map((o: any) => (
                  <div key={o.sha256 + o.go_number} className="p-3 rounded-xl bg-[#FAF8F1] border border-borderwarm text-xs space-y-1">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono font-bold text-ink">
                        {o.go_number} ({o.issue_date})
                      </span>
                      <a
                        href={o.full_pdf_url}
                        target="_blank"
                        rel="noreferrer"
                        className="font-semibold text-[#1F4470] inline-flex items-center gap-1 hover:underline"
                      >
                        Demo PDF <ExternalLink className="w-3 h-3" />
                      </a>
                    </div>
                    <p className="text-muted">{o.subject_title}</p>
                    <p className="font-mono text-[10.5px] text-civic-800">
                      SHA256: {o.sha256} • {o.used_gemini_layer2 ? 'Layer-1 PyMuPDF + Layer-2 Gemini JSON' : 'Layer-1 PyMuPDF Schedule'} • {o.mutations?.length || 0} rule card(s)
                    </p>
                  </div>
                ))}
              </div>
            )}
          </div>

          <div className="gov-card p-5 space-y-3 bg-[#17211C] text-[#D8E8DF] border-[#2A3F33]">
            <div className="flex items-center justify-between border-b border-[#2C4236] pb-2.5">
              <div className="flex items-center gap-2">
                <Terminal className="w-4 h-4 text-[#6EE7B7]" />
                <h3 className="font-serif text-xl font-semibold text-white">2-Layer Autonomous Scraper Telemetry</h3>
              </div>
              <span className="font-mono text-[10.5px] text-[#9CA3AF]">
                {labState?.last_synced_at || 'Idle'}
              </span>
            </div>
            <div className="font-mono text-[11px] space-y-1.5 max-h-[320px] overflow-y-auto pr-1 leading-relaxed">
              {(labState?.sync_logs || []).length === 0 ? (
                <p className="text-[#9CA3AF]">Waiting for Gazette scrape trigger...</p>
              ) : (
                labState.sync_logs.map((ln: string, idx: number) => (
                  <div key={idx} className="text-[#D1FAE5] border-b border-white/5 pb-1">
                    {ln}
                  </div>
                ))
              )}
            </div>
          </div>
        </section>
      </main>
    </div>
  );
};

export default RegulatoryLabApp;
