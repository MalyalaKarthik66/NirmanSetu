import React from 'react';
import type { VisualMapGeometry } from '../types';

export const SiteSetbackMap: React.FC<{ geom: VisualMapGeometry; projectTitle: string }> = ({ geom, projectTitle }) => {
  const pw = Math.max(geom.plot_width_m, 4);
  const pd = Math.max(geom.plot_depth_m, 4);

  const svgW = 620;
  const svgH = 380;
  const padX = 105;
  const padTop = 58;
  const padBottom = 68;
  const availW = svgW - padX * 2;
  const availH = svgH - padTop - padBottom;
  const scale = Math.min(availW / pw, availH / pd);

  const drawW = pw * scale;
  const drawH = pd * scale;
  const ox = (svgW - drawW) / 2;
  const oy = padTop + (availH - drawH) / 2;

  // Proposed building footprint inside plot based on proposed setbacks
  const pLeft = Math.min(drawW * 0.36, geom.prop_side1_setback_m * scale);
  const pRight = Math.min(drawW * 0.36, geom.prop_side2_setback_m * scale);
  const pRear = Math.min(drawH * 0.36, geom.prop_rear_setback_m * scale);
  const pFront = Math.min(drawH * 0.36, geom.prop_front_setback_m * scale);

  // Required setback dashed envelope
  const rLeft = Math.min(drawW * 0.42, geom.req_side1_setback_m * scale);
  const rRight = Math.min(drawW * 0.42, geom.req_side2_setback_m * scale);
  const rRear = Math.min(drawH * 0.42, geom.req_rear_setback_m * scale);
  const rFront = Math.min(drawH * 0.42, geom.req_front_setback_m * scale);

  const hasBuffer = geom.water_body_type !== 'NONE' && geom.required_water_buffer_m > 0;
  const bufH = hasBuffer ? Math.min(drawH * 0.34, Math.max(18, geom.required_water_buffer_m * scale * 0.55)) : 0;

  const allOk = geom.front_ok && geom.rear_ok && geom.side1_ok && geom.side2_ok && geom.buffer_ok;

  // Elevation bar height gauge
  const maxGauge = Math.max(geom.proposed_height_m, geom.permissible_height_cap_m || 24, 30) * 1.12;

  return (
    <div className="grid grid-cols-1 lg:grid-cols-4 gap-5">
      {/* Main 2D Cadastral / Setback SVG Canvas */}
      <div className="lg:col-span-3 gov-card p-5">
        <div className="flex flex-wrap items-center justify-between gap-2 mb-3">
          <div>
            <p className="text-[11px] font-semibold uppercase tracking-widest text-civic-700">
              Interactive 2D Parcel &amp; Setback Envelope
            </p>
            <h3 className="text-xl font-semibold text-ink">{projectTitle}</h3>
          </div>
          <div className="flex flex-wrap items-center gap-3 text-[11px] font-medium text-muted">
            <span className="flex items-center gap-1.5">
              <span className="w-3 h-3 rounded-sm bg-[#E4F0E8] border border-[#1F3A2D] inline-block" /> Plot Parcel
            </span>
            <span className="flex items-center gap-1.5">
              <span className="w-3 h-0.5 border-t-2 border-dashed border-[#1F3A2D] inline-block" /> Required Setback
            </span>
            <span className="flex items-center gap-1.5">
              <span className={`w-3 h-3 rounded-sm inline-block border ${allOk ? 'bg-[#C5DEC9] border-[#1E5631]' : 'bg-[#FBE7E5] border-[#A6261E]'}`} /> Proposed Footprint
            </span>
            {hasBuffer && (
              <span className="flex items-center gap-1.5">
                <span className="w-3 h-3 rounded-sm bg-[#D6E8F6] border border-[#1F6AA5] inline-block" /> Water Buffer
              </span>
            )}
          </div>
        </div>

        <div className="rounded-xl border border-borderwarm bg-[#FAF8F1] overflow-hidden">
          <svg viewBox={`0 0 ${svgW} ${svgH}`} className="w-full h-auto block">
            <defs>
              <pattern id="grid20" width="20" height="20" patternUnits="userSpaceOnUse">
                <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#EAE5D8" strokeWidth="0.7" />
              </pattern>
              <pattern id="waterHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                <line x1="0" y1="0" x2="0" y2="8" stroke="#1F6AA5" strokeOpacity="0.35" strokeWidth="2.2" />
              </pattern>
            </defs>

            <rect x="0" y="0" width={svgW} height={svgH} fill="url(#grid20)" />

            {/* North compass */}
            <g transform={`translate(${svgW - 44}, 32)`}>
              <circle cx="0" cy="0" r="15" fill="#FFFFFF" stroke="#D5CFC0" strokeWidth="1" />
              <polygon points="0,-10 3.5,2 0,0 -3.5,2" fill="#1F3A2D" />
              <text x="0" y="11" textAnchor="middle" fontSize="8" fontWeight="700" fill="#1F3A2D">N</text>
            </g>

            {/* Water body exterior indicator above rear boundary */}
            {hasBuffer && (
              <>
                <rect x={ox - 16} y={oy - 22} width={drawW + 32} height={22} fill="#CBE3F5" stroke="#1F6AA5" strokeWidth="1" rx="3" />
                <text x={ox + drawW / 2} y={oy - 8} textAnchor="middle" fontSize="9.5" fontWeight="700" fill="#144A75">
                  {geom.water_body_type.replace(/_/g, ' ')} — CERTIFIED FTL BOUNDARY
                </text>
              </>
            )}

            {/* Gross plot rectangle */}
            <rect x={ox} y={oy} width={drawW} height={drawH} fill="#EBF3ED" stroke="#1F3A2D" strokeWidth="2" />

            {/* Water body no-build buffer inside plot */}
            {hasBuffer && (
              <>
                <rect x={ox} y={oy} width={drawW} height={bufH} fill="url(#waterHatch)" stroke="#1F6AA5" strokeWidth="1" strokeDasharray="4 3" />
                <text x={ox + drawW / 2} y={oy + 12} textAnchor="middle" fontSize="7.4" fontWeight="700" fill="#144A75">
                  BUFFER: {geom.required_water_buffer_m}m (Tot-lot only)
                </text>
              </>
            )}

            {/* Required Setback Envelope (Dashed) */}
            <rect
              x={ox + rLeft}
              y={oy + rRear}
              width={Math.max(12, drawW - rLeft - rRight)}
              height={Math.max(12, drawH - rRear - rFront)}
              fill="none"
              stroke="#1F3A2D"
              strokeWidth="1.6"
              strokeDasharray="6 4"
            />

            {/* Proposed Building Footprint */}
            <rect
              x={ox + pLeft}
              y={oy + pRear}
              width={Math.max(16, drawW - pLeft - pRight)}
              height={Math.max(16, drawH - pRear - pFront)}
              fill={allOk ? '#C6DFCB' : '#F6D5D2'}
              stroke={allOk ? '#1E5631' : '#A6261E'}
              strokeWidth="2"
              rx="2"
            />

            {/* Edge violation highlights */}
            {!geom.front_ok && (
              <line x1={ox + pLeft} y1={oy + drawH - pFront} x2={ox + drawW - pRight} y2={oy + drawH - pFront} stroke="#A6261E" strokeWidth="4" />
            )}
            {!geom.rear_ok && (
              <line x1={ox + pLeft} y1={oy + pRear} x2={ox + drawW - pRight} y2={oy + pRear} stroke="#A6261E" strokeWidth="4" />
            )}
            {!geom.side1_ok && (
              <line x1={ox + pLeft} y1={oy + pRear} x2={ox + pLeft} y2={oy + drawH - pFront} stroke="#A6261E" strokeWidth="4" />
            )}
            {!geom.side2_ok && (
              <line x1={ox + drawW - pRight} y1={oy + pRear} x2={ox + drawW - pRight} y2={oy + drawH - pFront} stroke="#A6261E" strokeWidth="4" />
            )}

            {/* Corner splay */}
            {geom.corner_splay_m > 0 && (
              <polygon
                points={`${ox},${oy + drawH} ${ox + 22},${oy + drawH} ${ox},${oy + drawH - 22}`}
                fill="#E3DFD3"
                stroke="#8E5700"
                strokeWidth="1.2"
              />
            )}

            {/* Footprint center label */}
            <text x={ox + drawW / 2} y={oy + drawH / 2 - 2} textAnchor="middle" fontSize="9.0" fontWeight="700" fill={allOk ? '#14261E' : '#7D1B15'}>
              FOOTPRINT
            </text>
            <text x={ox + drawW / 2} y={oy + drawH / 2 + 10} textAnchor="middle" fontSize="8.2" fontWeight="600" fill={allOk ? '#2A4F3D' : '#A6261E'}>
              {geom.proposed_height_m.toFixed(1)}m • {pw.toFixed(0)}×{pd.toFixed(0)}m
            </text>

            {/* Abutting Road */}
            <rect x={ox - 48} y={oy + drawH + 4} width={drawW + 96} height={34} fill="#E4E1D8" stroke="#9C978B" strokeWidth="1" rx="2" />
            <line x1={ox - 44} y1={oy + drawH + 21} x2={ox + drawW + 44} y2={oy + drawH + 21} stroke="#FFFFFF" strokeWidth="1.5" strokeDasharray="8 6" />
            <text x={ox + drawW / 2} y={oy + drawH + 25} textAnchor="middle" fontSize="10" fontWeight="700" fill="#2F312B">
              ABUTTING ROAD: {geom.road_width_m.toFixed(1)} m (Statutory Rule 5(f)(xvii))
            </text>

            {/* Setback Dimension Callouts */}
            <text x={ox + drawW / 2} y={oy - (hasBuffer ? 28 : 9)} textAnchor="middle" fontSize="9.5" fontWeight="700" fill={geom.rear_ok ? '#1E5631' : '#A6261E'}>
              Rear: {geom.prop_rear_setback_m.toFixed(2)}m (Req ≥ {geom.req_rear_setback_m.toFixed(2)}m) {geom.rear_ok ? '✓' : '✗'}
            </text>
            <text x={ox + drawW / 2} y={oy + drawH + 54} textAnchor="middle" fontSize="9.5" fontWeight="700" fill={geom.front_ok ? '#1E5631' : '#A6261E'}>
              Front: {geom.prop_front_setback_m.toFixed(2)}m (Req ≥ {geom.req_front_setback_m.toFixed(2)}m) {geom.front_ok ? '✓' : '✗'}
            </text>
            <text x={ox - 8} y={oy + drawH / 2 - 4} textAnchor="end" fontSize="9" fontWeight="700" fill={geom.side1_ok ? '#1E5631' : '#A6261E'}>
              Side-1: {geom.prop_side1_setback_m.toFixed(2)}m
            </text>
            <text x={ox - 8} y={oy + drawH / 2 + 8} textAnchor="end" fontSize="8.5" fill="#5E6157">
              (Req ≥ {geom.req_side1_setback_m.toFixed(2)}m)
            </text>
            <text x={ox + drawW + 8} y={oy + drawH / 2 - 4} textAnchor="start" fontSize="9" fontWeight="700" fill={geom.side2_ok ? '#1E5631' : '#A6261E'}>
              Side-2: {geom.prop_side2_setback_m.toFixed(2)}m
            </text>
            <text x={ox + drawW + 8} y={oy + drawH / 2 + 8} textAnchor="start" fontSize="8.5" fill="#5E6157">
              (Req ≥ {geom.req_side2_setback_m.toFixed(2)}m)
            </text>
          </svg>
        </div>
      </div>

      {/* Vertical Elevation Height Comparison Gauge */}
      <div className="gov-card p-5 flex flex-col">
        <p className="text-[11px] font-semibold uppercase tracking-widest text-civic-700">Height Envelope</p>
        <h3 className="text-lg font-semibold text-ink mb-3">Statutory Elevation</h3>

        <div className="flex-1 flex items-end justify-center relative bg-[#FAF8F1] border border-borderwarm rounded-xl p-4 min-h-[240px]">
          {/* Reference Lines */}
          {[
            { label: 'Fire NOC 24m (Oct 2026)', val: 24, color: '#945B00' },
            { label: 'High-Rise 21m (G.O.95)', val: 21, color: '#1F4470' },
          ].map((ref) => {
            if (ref.val > maxGauge) return null;
            const bottomPct = (ref.val / maxGauge) * 100;
            return (
              <div
                key={ref.label}
                style={{ bottom: `${Math.min(92, Math.max(8, bottomPct))}%` }}
                className="absolute left-2 right-2 border-t border-dashed flex justify-end"
              >
                <span className="text-[9px] font-mono font-semibold bg-[#FAF8F1] px-1 -mt-2" style={{ color: ref.color }}>
                  {ref.label}
                </span>
              </div>
            );
          })}

          {geom.permissible_height_cap_m && (
            <div
              style={{ bottom: `${Math.min(92, Math.max(6, (geom.permissible_height_cap_m / maxGauge) * 100))}%` }}
              className="absolute left-2 right-2 border-t-2 border-[#A6261E] flex justify-start"
            >
              <span className="text-[9px] font-mono font-bold bg-[#FBE7E5] text-[#A6261E] px-1.5 rounded -mt-3">
                CAP {geom.permissible_height_cap_m}m
              </span>
            </div>
          )}

          {/* Building Tower Column */}
          <div className="relative flex flex-col items-center w-24 z-10">
            <span className="font-mono text-xs font-bold text-ink mb-1">
              {geom.proposed_height_m.toFixed(1)} m
            </span>
            <div
              className={`w-16 rounded-t-md border-2 transition-all ${
                geom.permissible_height_cap_m && geom.proposed_height_m > geom.permissible_height_cap_m
                  ? 'bg-[#FBE7E5] border-[#A6261E]'
                  : 'bg-[#C6DFCB] border-[#1F3A2D]'
              }`}
              style={{ height: `${Math.max(24, Math.min(200, (geom.proposed_height_m / maxGauge) * 200))}px` }}
            />
            <div className="w-24 h-2 bg-[#7A756A] rounded-full" />
          </div>
        </div>

        <p className="text-xs text-muted mt-3 leading-relaxed">
          {geom.permissible_height_cap_m
            ? `Special statutory height cap of ${geom.permissible_height_cap_m}m applies to this parcel.`
            : 'No special zone cap; governed by Table-III / Table-IV road width and setbacks.'}
        </p>
      </div>
    </div>
  );
};
