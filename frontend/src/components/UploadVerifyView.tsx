import React, { useRef, useState } from 'react';
import { CheckCircle2, FileText, Loader2, Play, Sparkles, UploadCloud } from 'lucide-react';
import { uploadAndExtractPdfs } from '../api';
import { DEFAULT_DRAFT } from '../App';
import type { ProvenanceField } from '../types';

export const UploadVerifyView: React.FC<{
  draft: any;
  setDraft: (d: any) => void;
  provenance: ProvenanceField[];
  setProvenance: (p: ProvenanceField[]) => void;
  onRunAudit: () => void;
  auditing: boolean;
}> = ({ draft, setDraft, provenance, setProvenance, onRunAudit, auditing }) => {
  const fileRef = useRef<HTMLInputElement>(null);
  const [files, setFiles] = useState<File[]>([]);
  const [extracting, setExtracting] = useState(false);
  const [extractResult, setExtractResult] = useState<any>(null);
  const [error, setError] = useState<string | null>(null);

  const handleFiles = async (selected: FileList | null) => {
    if (!selected || selected.length === 0) return;
    const arr = Array.from(selected).filter((f) => f.name.toLowerCase().endsWith('.pdf'));
    if (arr.length === 0) {
      setError('Please upload valid PDF submission documents (Sale Deed, Survey Extract, Architectural Plan, Structural Certificate & NOCs).');
      return;
    }
    setError(null);
    setFiles(arr);
    setExtracting(true);
    try {
      const res = await uploadAndExtractPdfs(arr);
      setExtractResult(res);
      setProvenance(res.provenance || []);
      // Merge extracted values onto a clean baseline draft so no prior upload's flags leak across projects!
      setDraft({
        ...DEFAULT_DRAFT,
        plot: { ...DEFAULT_DRAFT.plot, ...(res.extracted_plot || {}) },
        building: { ...DEFAULT_DRAFT.building, ...(res.extracted_building || {}) },
        cross_doc: { ...(res.extracted_cross_doc || {}) },
        extracted_provenance: res.provenance || [],
      });
    } catch (e: any) {
      setError(e.message || 'Document extraction failed.');
    } finally {
      setExtracting(false);
    }
  };

  const updPlot = (k: string, v: any) => setDraft({ ...draft, plot: { ...draft.plot, [k]: v } });
  const updBldg = (k: string, v: any) => setDraft({ ...draft, building: { ...draft.building, [k]: v } });

  return (
    <div className="space-y-6">
      <div className="gov-card p-5 border-l-4 border-l-civic-800 flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-[11px] font-bold uppercase tracking-widest text-amber-700">
            MA&amp;UD Online Citizen Service • Pre-Submission Building Plan Verification
          </p>
          <h2 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900 mt-0.5">
            Upload Building Plans, Title Deeds &amp; Departmental NOCs
          </h2>
        </div>
        <button onClick={onRunAudit} disabled={auditing} className="btn-civic px-6 py-2.5 text-sm inline-flex items-center gap-2">
          {auditing ? <Loader2 className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
          {auditing ? 'Running Statutory Scrutiny...' : 'Verify Plan & Generate Compliance Report'}
        </button>
      </div>

      {/* Multi-PDF Dropzone */}
      <div
        onClick={() => fileRef.current?.click()}
        onDragOver={(e) => e.preventDefault()}
        onDrop={(e) => {
          e.preventDefault();
          handleFiles(e.dataTransfer.files);
        }}
        className="gov-card-warm border-2 border-dashed border-[#C7C1B0] hover:border-civic-700 p-8 text-center cursor-pointer transition"
      >
        <input
          ref={fileRef}
          type="file"
          multiple
          accept=".pdf"
          className="hidden"
          onChange={(e) => handleFiles(e.target.files)}
        />
        <UploadCloud className="w-10 h-10 mx-auto text-civic-800 mb-2.5" />
        <p className="font-serif text-xl font-semibold text-civic-900">
          Drop your building permission PDF documents here (or click to browse)
        </p>
        <p className="text-xs text-muted mt-1 max-w-2xl mx-auto">
          Enclose Registered Sale Deed, Survey &amp; Master Plan Land-Use Extract, Architectural Plan &amp; Area Schedule,
          Structural Stability Certificate, and Applicable NOCs (Fire, AAI, Revenue/Irrigation) in PDF format.
        </p>
        {extracting && (
          <div className="mt-4 inline-flex items-center gap-2 text-sm font-medium text-civic-800 bg-civic-100 px-4 py-1.5 rounded-full">
            <Loader2 className="w-4 h-4 animate-spin" />
            Parsing PDFs with Layer-1 PyMuPDF &amp; Layer-2 Gemini Vision...
          </div>
        )}
        {error && <p className="mt-3 text-xs font-semibold text-[#A6261E]">{error}</p>}
      </div>

      {/* Extracted File Cards */}
      {extractResult && (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          {extractResult.documents.map((d: any) => (
            <div key={d.filename} className="gov-card p-3.5 flex items-start gap-3">
              <FileText className="w-5 h-5 text-civic-800 mt-0.5 shrink-0" />
              <div className="min-w-0">
                <p className="text-xs font-semibold text-ink truncate" title={d.filename}>{d.filename}</p>
                <p className="text-[11px] font-mono text-muted mt-0.5">
                  {d.pages} pg • {d.mode}
                </p>
                <div className="mt-1.5 flex flex-wrap gap-1">
                  {(d.detected_tags || []).slice(0, 3).map((t: string) => (
                    <span key={t} className="text-[9.5px] font-semibold bg-civic-50 text-civic-800 border border-borderwarm px-1.5 py-0.5 rounded">
                      {t.replace(/_/g, ' ')}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Layer 3 Human Verification Form */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <div className="lg:col-span-2 gov-card p-5 space-y-5">
          <div className="flex items-center justify-between border-b border-borderwarm pb-3">
            <div>
              <h3 className="font-serif text-xl font-semibold text-ink">Layer-3 Human Verification &amp; Overrides</h3>
              <p className="text-xs text-muted">Confirm extracted metrics before deterministic statutory scrutiny executes.</p>
            </div>
            <span className="inline-flex items-center gap-1 text-[11px] font-semibold bg-civic-100 text-civic-800 px-2.5 py-1 rounded-full">
              <CheckCircle2 className="w-3.5 h-3.5" /> Ready to Verify
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-3.5">
            <label className="md:col-span-2 text-xs font-semibold text-muted">
              Project Title
              <input className="gov-input mt-1" value={draft.plot.project_title} onChange={(e) => updPlot('project_title', e.target.value)} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Locality
              <input className="gov-input mt-1" value={draft.plot.locality} onChange={(e) => updPlot('locality', e.target.value)} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Revenue Village
              <input className="gov-input mt-1" value={draft.plot.revenue_village} onChange={(e) => updPlot('revenue_village', e.target.value)} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Survey No.
              <input className="gov-input mt-1" value={draft.plot.survey_no} onChange={(e) => updPlot('survey_no', e.target.value)} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Occupancy Category
              <select className="gov-input mt-1" value={draft.building.occupancy_category} onChange={(e) => updBldg('occupancy_category', e.target.value)}>
                {[
                  'INDIVIDUAL_RESIDENTIAL', 'RESIDENTIAL_APARTMENT', 'GROUP_HOUSING', 'COMMERCIAL_OFFICE',
                  'RETAIL_SHOPPING_MALL', 'HOTEL_HOSPITALITY', 'HOSPITAL_NURSING_HOME', 'SCHOOL_EDUCATIONAL',
                  'MULTIPLEX_COMPLEX', 'IT_ITES_COMPLEX', 'STANDALONE_INDUSTRY', 'HOSTEL_DORMITORY', 'NOVEL_UNLISTED_USE',
                ].map((o) => <option key={o} value={o}>{o.replace(/_/g, ' ')}</option>)}
              </select>
            </label>

            <label className="text-xs font-semibold text-muted">
              Gross Plot Area (sq.m)
              <input type="number" step="0.01" className="gov-input mt-1 font-mono" value={draft.plot.gross_plot_area_sqm} onChange={(e) => updPlot('gross_plot_area_sqm', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Declared Road Width
              <div className="flex gap-1.5 mt-1">
                <input type="number" step="0.1" className="gov-input font-mono" value={draft.plot.road_width_value} onChange={(e) => updPlot('road_width_value', Number(e.target.value))} />
                <select className="gov-input w-20 font-mono" value={draft.plot.road_width_unit} onChange={(e) => updPlot('road_width_unit', e.target.value)}>
                  <option value="FT">FT</option>
                  <option value="M">M</option>
                </select>
              </div>
            </label>
            <label className="text-xs font-semibold text-muted">
              Layout Status
              <select className="gov-input mt-1" value={draft.plot.layout_status} onChange={(e) => updPlot('layout_status', e.target.value)}>
                <option value="APPROVED_LAYOUT">Approved Layout</option>
                <option value="LRS_REGULARIZED">LRS Regularized</option>
                <option value="GRAMAKANTAM_ABADI">Gramakantam / Abadi</option>
                <option value="UNAPPROVED_PLOT">Unapproved Plot</option>
              </select>
            </label>

            <label className="text-xs font-semibold text-muted">
              Total Physical Height (m)
              <input type="number" step="0.1" className="gov-input mt-1 font-mono" value={draft.building.total_physical_height_m} onChange={(e) => updBldg('total_physical_height_m', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Height Excl. Stilt/Podium (m)
              <input type="number" step="0.1" className="gov-input mt-1 font-mono" value={draft.building.height_excl_stilt_or_podium_m} onChange={(e) => updBldg('height_excl_stilt_or_podium_m', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Habitable Floors
              <input type="number" className="gov-input mt-1 font-mono" value={draft.building.above_ground_habitable_floors} onChange={(e) => updBldg('above_ground_habitable_floors', Number(e.target.value))} />
            </label>

            <label className="text-xs font-semibold text-muted">
              Total Habitable BUA (sq.m)
              <input type="number" className="gov-input mt-1 font-mono" value={draft.building.total_habitable_bua_sqm} onChange={(e) => updBldg('total_habitable_bua_sqm', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Parking Provided (sq.m)
              <input type="number" className="gov-input mt-1 font-mono" value={draft.building.provided_parking_area_sqm} onChange={(e) => updBldg('provided_parking_area_sqm', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              TDR Submitted at Permit (sq.m)
              <input type="number" className="gov-input mt-1 font-mono" value={draft.building.tdr_submitted_at_permit_sqm} onChange={(e) => updBldg('tdr_submitted_at_permit_sqm', Number(e.target.value))} />
            </label>

            <label className="text-xs font-semibold text-muted">
              Front Setback (m)
              <input type="number" step="0.1" className="gov-input mt-1 font-mono" value={draft.building.front_setback_m} onChange={(e) => updBldg('front_setback_m', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Rear Setback (m)
              <input type="number" step="0.1" className="gov-input mt-1 font-mono" value={draft.building.rear_setback_m} onChange={(e) => updBldg('rear_setback_m', Number(e.target.value))} />
            </label>
            <label className="text-xs font-semibold text-muted">
              Side-1 / Side-2 Setback (m)
              <div className="flex gap-1.5 mt-1">
                <input type="number" step="0.1" className="gov-input font-mono" value={draft.building.side1_setback_m} onChange={(e) => updBldg('side1_setback_m', Number(e.target.value))} />
                <input type="number" step="0.1" className="gov-input font-mono" value={draft.building.side2_setback_m} onChange={(e) => updBldg('side2_setback_m', Number(e.target.value))} />
              </div>
            </label>
          </div>
          {files.length > 0 && (
            <p className="text-[11px] text-civic-800 font-medium">
              Loaded {files.length} PDF(s) — {extractResult?.detected_uploaded_docs?.length || 0} statutory document tag(s) auto-detected.
            </p>
          )}
        </div>

        {/* Provenance Audit Panel */}
        <div className="gov-card p-5 flex flex-col">
          <div className="flex items-center gap-2 border-b border-borderwarm pb-3 mb-3">
            <Sparkles className="w-4 h-4 text-civic-800" />
            <h3 className="font-serif text-lg font-semibold text-ink">Source Provenance</h3>
          </div>
          <div className="space-y-2 max-h-[420px] overflow-y-auto pr-1">
            {provenance.length === 0 ? (
              <p className="text-xs text-muted leading-relaxed">
                Upload PDFs above to inspect per-field source document, page number, and extraction confidence scores here.
              </p>
            ) : (
              provenance.slice(0, 18).map((p, idx) => (
                <div key={idx} className="p-2.5 rounded-lg bg-[#FAF8F1] border border-borderwarm text-xs">
                  <div className="flex justify-between gap-2">
                    <span className="font-mono font-semibold text-civic-800 truncate">{p.field_name}</span>
                    <span className="font-mono text-[10px] text-muted">{Math.round(p.confidence * 100)}%</span>
                  </div>
                  <p className="font-semibold text-ink mt-0.5 truncate">{String(p.value)}</p>
                  <p className="text-[10px] text-muted truncate">
                    {p.source_document} • Page {p.page_number}
                  </p>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
