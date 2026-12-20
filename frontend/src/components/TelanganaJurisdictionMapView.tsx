import React, { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import { Building2, Droplets, Layers, MapPin, ShieldCheck, ZoomIn } from 'lucide-react';
import {
  HYDERABAD_CORPORATIONS,
  HYDERABAD_MAJOR_WATER_BODIES,
  TELANGANA_DISTRICTS,
  type JurisdictionFeature,
} from '../data/gisDatasets';

export const TelanganaJurisdictionMapView: React.FC = () => {
  const mapElRef = useRef<HTMLDivElement>(null);
  const mapObjRef = useRef<L.Map | null>(null);
  const layerGroupRef = useRef<L.LayerGroup | null>(null);

  const [zoomLevel, setZoomLevel] = useState<number>(7);
  const [selected, setSelected] = useState<JurisdictionFeature>(HYDERABAD_CORPORATIONS[0]);
  const [showWaterBodies, setShowWaterBodies] = useState<boolean>(true);
  const [baseMode, setBaseMode] = useState<'STREET' | 'SATELLITE'>('STREET');

  useEffect(() => {
    if (!mapElRef.current) return;

    const map = L.map(mapElRef.current, {
      center: [17.75, 78.65],
      zoom: 7,
      minZoom: 6,
      maxZoom: 18,
    });
    mapObjRef.current = map;

    const group = L.layerGroup().addTo(map);
    layerGroupRef.current = group;

    map.on('zoomend', () => {
      setZoomLevel(map.getZoom());
    });

    return () => {
      map.remove();
      mapObjRef.current = null;
      layerGroupRef.current = null;
    };
  }, []);

  // Update tile layer cleanly
  useEffect(() => {
    const map = mapObjRef.current;
    if (!map) return;

    map.eachLayer((layer) => {
      if (layer instanceof L.TileLayer) {
        map.removeLayer(layer);
      }
    });

    const tileUrl =
      baseMode === 'SATELLITE'
        ? 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
        : 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png';
    L.tileLayer(tileUrl, {
      attribution: baseMode === 'SATELLITE' ? 'Tiles &copy; Esri | NirmanSetu GIS' : '&copy; OpenStreetMap | NirmanSetu GIS',
      maxZoom: 18,
    }).addTo(map);
  }, [baseMode]);

  // Draw zoom-aware Districts (< 10) OR Municipal Corporations (>= 10) + Water Bodies
  useEffect(() => {
    const group = layerGroupRef.current;
    if (!group) return;
    group.clearLayers();

    const showCorporations = zoomLevel >= 10;

    if (!showCorporations) {
      TELANGANA_DISTRICTS.forEach((d) => {
        const poly = L.polygon(d.coords, {
          color: d.color,
          weight: selected.id === d.id ? 3.5 : 1.8,
          fillColor: d.color,
          fillOpacity: selected.id === d.id ? 0.38 : 0.18,
        });
        poly.bindTooltip(`<strong>${d.name}</strong><br/>${d.areaLabel}`, { sticky: true });
        poly.on('click', () => setSelected(d));
        poly.addTo(group);
      });
    } else {
      HYDERABAD_CORPORATIONS.forEach((c) => {
        const poly = L.polygon(c.coords, {
          color: c.color,
          weight: selected.id === c.id ? 4 : 2.5,
          dashArray: c.id === 'corp-hmda' ? '8,5' : undefined,
          fillColor: c.color,
          fillOpacity: selected.id === c.id ? 0.35 : c.id === 'corp-hmda' ? 0.08 : 0.22,
        });
        poly.bindTooltip(`<strong>${c.name}</strong><br/>Click for rules`, { sticky: true });
        poly.on('click', () => setSelected(c));
        poly.addTo(group);
      });
    }

    if (showWaterBodies) {
      HYDERABAD_MAJOR_WATER_BODIES.forEach((wb) => {
        const poly = L.polygon(wb.coords, {
          color: '#0369A1',
          weight: selected.id === wb.id ? 3.5 : 2,
          fillColor: '#0EA5E9',
          fillOpacity: selected.id === wb.id ? 0.65 : 0.45,
        });
        poly.bindTooltip(`<strong>${wb.name}</strong><br/>${wb.bufferLimit}`, { sticky: true });
        poly.on('click', () => setSelected(wb));
        poly.addTo(group);
      });
    }
  }, [zoomLevel, selected, showWaterBodies]);

  const zoomToHyderabad = () => {
    mapObjRef.current?.setView([17.42, 78.44], 11, { animate: true });
  };

  const resetToTelangana = () => {
    mapObjRef.current?.setView([17.75, 78.65], 7, { animate: true });
  };

  return (
    <div className="space-y-5">
      {/* Header Strip */}
      <div className="gov-card p-4 sm:p-5 border-l-4 border-l-civic-800 flex flex-wrap items-center justify-between gap-3 sm:gap-4">
        <div>
          <p className="text-[11px] sm:text-xs font-bold uppercase tracking-wider text-amber-700">
            Citizen Service 03 • State Spatial &amp; Municipal Jurisdiction Atlas
          </p>
          <h1 className="font-serif text-xl sm:text-3xl font-bold text-civic-900 mt-0.5">
            Telangana District, CURE Municipality &amp; Water-Body Buffer Map
          </h1>
          <p className="text-xs text-muted mt-1">
            Inspect Telangana districts, then <strong>zoom into Hyderabad</strong> to reveal color-coded municipal corporation borders (GHMC Core, Cyberabad MC, Malkajgiri MC, HMDA) and blue FTL lake buffers.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2 w-full sm:w-auto">
          <button
            type="button"
            onClick={zoomToHyderabad}
            className="btn-civic flex-1 sm:flex-initial justify-center px-3.5 sm:px-4 py-2 text-xs inline-flex items-center gap-1.5"
          >
            <ZoomIn className="w-3.5 h-3.5" />
            Zoom to Hyderabad
          </button>
          <button
            type="button"
            onClick={resetToTelangana}
            className="btn-outline-civic flex-1 sm:flex-initial justify-center px-3.5 py-2 text-xs"
          >
            Full Telangana
          </button>
        </div>
      </div>

      {/* Layer Controls */}
      <div className="flex flex-wrap items-center justify-between gap-3 px-1 text-xs">
        <div className="flex flex-wrap items-center gap-3">
          <span className="font-mono font-bold px-2.5 py-1 rounded bg-civic-100 text-civic-900">
            Zoom: {zoomLevel} &bull; Mode: {zoomLevel >= 10 ? 'Municipal Corporations (CURE)' : 'Telangana Districts'}
          </span>
          <label className="inline-flex items-center gap-1.5 font-semibold text-civic-900 cursor-pointer">
            <input
              type="checkbox"
              checked={showWaterBodies}
              onChange={(e) => setShowWaterBodies(e.target.checked)}
              className="accent-sky-600"
            />
            <Droplets className="w-3.5 h-3.5 text-sky-600" />
            Show Water Bodies &amp; FTL Buffers
          </label>
        </div>

        <div className="flex items-center gap-1 bg-white border border-borderwarm rounded-lg p-0.5">
          <button
            type="button"
            onClick={() => setBaseMode('STREET')}
            className={`px-2.5 py-1 rounded font-bold inline-flex items-center gap-1 ${
              baseMode === 'STREET' ? 'bg-civic-800 text-white' : 'text-civic-900 hover:bg-civic-50'
            }`}
          >
            <Layers className="w-3 h-3" /> Map
          </button>
          <button
            type="button"
            onClick={() => setBaseMode('SATELLITE')}
            className={`px-2.5 py-1 rounded font-bold inline-flex items-center gap-1 ${
              baseMode === 'SATELLITE' ? 'bg-civic-800 text-white' : 'text-civic-900 hover:bg-civic-50'
            }`}
          >
            <Layers className="w-3 h-3" /> Satellite
          </button>
        </div>
      </div>

      {/* Main Split: Left 8 Cols Interactive Map + Right 4 Cols Jurisdiction & Rules Inspector */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-stretch">
        <div className="lg:col-span-8 gov-card overflow-hidden relative flex flex-col">
          <div ref={mapElRef} className="w-full h-[340px] sm:h-[460px] lg:h-[540px] z-0" />
          {/* Desktop Floating Legend */}
          <div className="hidden sm:block absolute bottom-3 left-3 z-[400] bg-white/95 backdrop-blur border border-borderwarm rounded-lg p-2.5 shadow text-[11px] space-y-1">
            <p className="font-bold text-civic-900 uppercase tracking-wider text-[10px]">Active Borders Legend</p>
            <div className="flex items-center gap-2"><span className="w-3 h-3 rounded-sm bg-[#047857] inline-block" /> GHMC Core</div>
            <div className="flex items-center gap-2"><span className="w-3 h-3 rounded-sm bg-[#2563EB] inline-block" /> Cyberabad MC (CMC)</div>
            <div className="flex items-center gap-2"><span className="w-3 h-3 rounded-sm bg-[#D97706] inline-block" /> Malkajgiri MC (MMC)</div>
            <div className="flex items-center gap-2"><span className="w-3 h-3 rounded-sm bg-[#7C3AED] inline-block" /> HMDA ORR Corridor</div>
            <div className="flex items-center gap-2"><span className="w-3 h-3 rounded-sm bg-[#0EA5E9] inline-block" /> Lake FTL + 30m Buffer</div>
          </div>
          {/* Mobile Compact Inline Legend */}
          <div className="sm:hidden bg-white border-t border-borderwarm px-3 py-2 flex flex-wrap gap-x-3 gap-y-1 text-[10.5px] font-medium text-civic-900">
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#047857]" /> GHMC</span>
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#2563EB]" /> CMC</span>
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#D97706]" /> MMC</span>
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#7C3AED]" /> HMDA</span>
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#0EA5E9]" /> FTL Buffer</span>
          </div>
        </div>

        {/* Right Sidebar Inspector */}
        <aside className="lg:col-span-4 gov-card p-5 flex flex-col justify-between space-y-4">
          <div className="space-y-4">
            <div className="border-b border-borderwarm pb-3">
              <span
                className="inline-block text-[10.5px] font-bold uppercase tracking-wider px-2.5 py-0.5 rounded text-white"
                style={{ backgroundColor: selected.color }}
              >
                {selected.level === 'WATER_BODY'
                  ? 'Water Body / FTL Zone'
                  : selected.level === 'CORPORATION'
                  ? 'Municipal Corporation Division'
                  : 'Telangana District'}
              </span>
              <h2 className="font-serif text-xl font-bold text-civic-900 mt-1.5">{selected.name}</h2>
              <p className="text-xs font-mono text-muted mt-0.5">{selected.areaLabel}</p>
            </div>

            <div className="space-y-2.5 text-xs">
              <div className="p-3 rounded-lg bg-[#FAF8F1] border border-borderwarm">
                <p className="font-bold text-civic-800 uppercase text-[10px]">Sanctioning / Regulatory Authority</p>
                <p className="font-semibold text-ink mt-0.5">{selected.authority}</p>
              </div>

              <div className="p-3 rounded-lg bg-[#FAF8F1] border border-borderwarm">
                <p className="font-bold text-civic-800 uppercase text-[10px]">Governing Master Plan</p>
                <p className="font-semibold text-ink mt-0.5">{selected.masterPlan}</p>
              </div>

              {selected.bufferLimit && (
                <div className="p-3 rounded-lg bg-sky-50 border border-sky-300 text-sky-950">
                  <p className="font-bold uppercase text-[10px]">No-Construction Buffer Limit</p>
                  <p className="font-bold mt-0.5">{selected.bufferLimit}</p>
                </div>
              )}
            </div>

            <div className="space-y-2">
              <p className="text-xs font-bold uppercase tracking-wider text-civic-900 flex items-center gap-1.5">
                <ShieldCheck className="w-4 h-4 text-emerald-700" />
                Applicable Rules &amp; Restrictions
              </p>
              <ul className="space-y-2 text-xs text-ink">
                {selected.rules.map((r) => (
                  <li key={r} className="p-2.5 rounded-lg bg-civic-50 border border-[#C6DEC9] leading-relaxed">
                    {r}
                  </li>
                ))}
              </ul>
            </div>
          </div>

          <div className="pt-3 border-t border-borderwarm space-y-2">
            <p className="text-[11px] font-mono text-muted">
              <strong>Statutory Ref:</strong> {selected.governingGO}
            </p>
            <div className="grid grid-cols-2 gap-2">
              {HYDERABAD_CORPORATIONS.slice(0, 4).map((c) => (
                <button
                  key={c.id}
                  type="button"
                  onClick={() => {
                    setSelected(c);
                    zoomToHyderabad();
                  }}
                  className="text-left px-2.5 py-1.5 rounded border border-borderwarm hover:border-civic-800 text-[10.5px] font-bold text-civic-900 truncate"
                >
                  <Building2 className="w-3 h-3 inline mr-1" />
                  {c.name.split(' ')[0]}
                </button>
              ))}
            </div>
            <p className="text-[10.5px] text-muted flex items-center gap-1">
              <MapPin className="w-3 h-3 text-amber-700" />
              Click any highlighted region or blue lake on the map to inspect rules.
            </p>
          </div>
        </aside>
      </div>
    </div>
  );
};
