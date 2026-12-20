import React, { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import {
  AlertTriangle,
  Crosshair,
  Droplets,
  Layers,
  MapPin,
  Route,
  ShieldAlert,
  Store,
} from 'lucide-react';
import {
  LOCALITY_CONSTRAINT_PRESETS,
  type LocalityConstraintFeature,
  type LocalityPreset,
} from '../data/gisDatasets';

export const LocalityConstraintMapView: React.FC = () => {
  const mapElRef = useRef<HTMLDivElement>(null);
  const mapObjRef = useRef<L.Map | null>(null);
  const groupRef = useRef<L.LayerGroup | null>(null);

  const [activePreset, setActivePreset] = useState<LocalityPreset>(LOCALITY_CONSTRAINT_PRESETS[0]); // Default: L.B. Nagar
  const [selectedFeature, setSelectedFeature] = useState<LocalityConstraintFeature>(
    LOCALITY_CONSTRAINT_PRESETS[0].features[0]
  );
  const [showWater, setShowWater] = useState<boolean>(true);
  const [showRoads, setShowRoads] = useState<boolean>(true);
  const [showMalls, setShowMalls] = useState<boolean>(true);
  const [baseMode, setBaseMode] = useState<'STREET' | 'SATELLITE'>('STREET');
  const [gpsStatus, setGpsStatus] = useState<string>('');

  useEffect(() => {
    if (!mapElRef.current) return;
    const map = L.map(mapElRef.current, {
      center: activePreset.center,
      zoom: activePreset.zoom,
      minZoom: 12,
      maxZoom: 19,
    });
    mapObjRef.current = map;
    groupRef.current = L.layerGroup().addTo(map);
    return () => {
      map.remove();
      mapObjRef.current = null;
      groupRef.current = null;
    };
  }, []);

  // Switch map base tiles
  useEffect(() => {
    const map = mapObjRef.current;
    if (!map) return;
    map.eachLayer((layer) => {
      if (layer instanceof L.TileLayer) {
        map.removeLayer(layer);
      }
    });
    const url =
      baseMode === 'SATELLITE'
        ? 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
        : 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png';
    L.tileLayer(url, {
      attribution: baseMode === 'SATELLITE' ? 'Tiles &copy; Esri | NirmanSetu' : '&copy; OpenStreetMap | NirmanSetu',
      maxZoom: 19,
    }).addTo(map);
  }, [baseMode]);

  // Center map when locality preset changes
  useEffect(() => {
    mapObjRef.current?.setView(activePreset.center, activePreset.zoom, { animate: true });
    setSelectedFeature(activePreset.features[0]);
  }, [activePreset]);

  // Render Water Bodies (Blue), Major Highways/Roads (Red), Commercial Malls (Amber)
  useEffect(() => {
    const group = groupRef.current;
    if (!group) return;
    group.clearLayers();

    activePreset.features.forEach((f) => {
      if (f.type === 'WATER_BODY' && !showWater) return;
      if (f.type === 'MAJOR_ROAD' && !showRoads) return;
      if (f.type === 'MALL_COMMERCIAL' && !showMalls) return;

      const isSelected = selectedFeature.id === f.id;
      const color =
        f.type === 'WATER_BODY' ? '#0284C7' : f.type === 'MAJOR_ROAD' ? '#DC2626' : '#D97706';

      let layer: L.Layer | null = null;

      if (f.geometryKind === 'polygon') {
        layer = L.polygon(f.coords as [number, number][], {
          color: isSelected ? '#14261E' : color,
          weight: isSelected ? 4 : 2.5,
          fillColor: color,
          fillOpacity: isSelected ? 0.62 : 0.40,
        });
      } else if (f.geometryKind === 'circle') {
        layer = L.circle(f.coords as [number, number], {
          radius: f.radiusM || 180,
          color: isSelected ? '#14261E' : color,
          weight: isSelected ? 4 : 2.5,
          fillColor: color,
          fillOpacity: isSelected ? 0.55 : 0.32,
        });
      } else if (f.geometryKind === 'polyline') {
        layer = L.polyline(f.coords as [number, number][], {
          color: isSelected ? '#991B1B' : color,
          weight: isSelected ? 10 : 7,
          opacity: isSelected ? 0.95 : 0.78,
        });
      }

      if (layer) {
        (layer as L.Path).on('click', () => setSelectedFeature(f));
        if ('bindTooltip' in layer) {
          (layer as L.Path).bindTooltip(
            `<strong>${f.name}</strong><br/>Click for statutory building restrictions`,
            { sticky: true }
          );
        }
        layer.addTo(group);
      }
    });
  }, [activePreset, selectedFeature, showWater, showRoads, showMalls]);

  const handleUseMyLocation = () => {
    if (!navigator.geolocation) {
      setGpsStatus('Geolocation unavailable in this browser — showing L.B. Nagar site view.');
      return;
    }
    setGpsStatus('Requesting device GPS location...');
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        const { latitude, longitude } = pos.coords;
        setGpsStatus(`Live GPS pinned: ${latitude.toFixed(5)}°N, ${longitude.toFixed(5)}°E`);
        mapObjRef.current?.setView([latitude, longitude], 15, { animate: true });
        if (groupRef.current) {
          L.circleMarker([latitude, longitude], {
            radius: 9,
            color: '#FFFFFF',
            weight: 3,
            fillColor: '#10B981',
            fillOpacity: 1,
          })
            .bindPopup('<strong>Your Current Location</strong>')
            .addTo(groupRef.current)
            .openPopup();
        }
      },
      () => {
        setGpsStatus('GPS permission denied — keeping L.B. Nagar site constraints active.');
      }
    );
  };

  return (
    <div className="space-y-5">
      {/* Header Banner */}
      <div className="gov-card p-4 sm:p-5 border-l-4 border-l-amber-600 flex flex-wrap items-center justify-between gap-3 sm:gap-4">
        <div>
          <p className="text-[11px] sm:text-xs font-bold uppercase tracking-wider text-amber-700">
            Citizen Service 04 • Local Site &amp; Pre-Purchase Constraint Explorer
          </p>
          <h1 className="font-serif text-xl sm:text-3xl font-bold text-civic-900 mt-0.5">
            Local Site Constraints Map — Water Bodies, Highways &amp; Commercial Malls
          </h1>
          <p className="text-xs text-muted mt-1">
            Before purchasing land or designing a building, click any <strong className="text-sky-700">Blue Water Body</strong>,{' '}
            <strong className="text-red-700">Red Highway/Main Road</strong>, or <strong className="text-amber-700">Amber Mall Zone</strong> to view exact no-construction limits and setback rules.
          </p>
        </div>

        <button
          type="button"
          onClick={handleUseMyLocation}
          className="btn-civic w-full sm:w-auto justify-center px-4 py-2.5 text-xs inline-flex items-center gap-1.5 shrink-0"
        >
          <Crosshair className="w-4 h-4 text-amber-400" />
          Use My Current GPS Location
        </button>
      </div>

      {/* Locality Switcher & Layer Toggles */}
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          {LOCALITY_CONSTRAINT_PRESETS.map((loc) => (
            <button
              key={loc.id}
              type="button"
              onClick={() => setActivePreset(loc)}
              className={`px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                activePreset.id === loc.id
                  ? 'bg-civic-800 text-white border-civic-800'
                  : 'bg-white text-civic-900 border-borderwarm hover:bg-civic-50'
              }`}
            >
              <MapPin className="w-3 h-3 inline mr-1" />
              {loc.name}
            </button>
          ))}
        </div>

        <div className="flex flex-wrap items-center gap-3 text-xs">
          <label className="inline-flex items-center gap-1.5 font-semibold text-sky-800 cursor-pointer">
            <input type="checkbox" checked={showWater} onChange={(e) => setShowWater(e.target.checked)} className="accent-sky-600" />
            <Droplets className="w-3.5 h-3.5" /> Water Bodies
          </label>
          <label className="inline-flex items-center gap-1.5 font-semibold text-red-800 cursor-pointer">
            <input type="checkbox" checked={showRoads} onChange={(e) => setShowRoads(e.target.checked)} className="accent-red-600" />
            <Route className="w-3.5 h-3.5" /> Highways / Roads
          </label>
          <label className="inline-flex items-center gap-1.5 font-semibold text-amber-800 cursor-pointer">
            <input type="checkbox" checked={showMalls} onChange={(e) => setShowMalls(e.target.checked)} className="accent-amber-600" />
            <Store className="w-3.5 h-3.5" /> Malls &amp; Hubs
          </label>

          <div className="flex items-center gap-1 bg-white border border-borderwarm rounded-lg p-0.5">
            <button
              type="button"
              onClick={() => setBaseMode('STREET')}
              className={`px-2 py-1 rounded font-bold inline-flex items-center gap-1 ${
                baseMode === 'STREET' ? 'bg-civic-800 text-white' : 'text-civic-900'
              }`}
            >
              <Layers className="w-3 h-3" /> Map
            </button>
            <button
              type="button"
              onClick={() => setBaseMode('SATELLITE')}
              className={`px-2 py-1 rounded font-bold inline-flex items-center gap-1 ${
                baseMode === 'SATELLITE' ? 'bg-civic-800 text-white' : 'text-civic-900'
              }`}
            >
              <Layers className="w-3 h-3" /> Satellite
            </button>
          </div>
        </div>
      </div>

      {gpsStatus && (
        <div className="px-3.5 py-2 rounded-lg bg-civic-50 border border-[#C6DEC9] text-xs font-medium text-civic-900">
          {gpsStatus}
        </div>
      )}

      {/* Main Split View: Left 8 Cols Interactive Map + Right 4 Cols Statutory Constraints Inspector */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-stretch">
        <div className="lg:col-span-8 gov-card overflow-hidden relative flex flex-col">
          <div ref={mapElRef} className="w-full h-[340px] sm:h-[460px] lg:h-[540px] z-0" />
          {/* Desktop Floating Legend */}
          <div className="hidden sm:block absolute bottom-3 left-3 z-[400] bg-white/95 backdrop-blur border border-borderwarm rounded-lg p-2.5 shadow text-[11px] space-y-1">
            <p className="font-bold text-civic-900 uppercase text-[10px]">Constraint Overlays ({activePreset.name})</p>
            <div className="flex items-center gap-2"><span className="w-3.5 h-3 rounded-sm bg-[#0284C7] inline-block" /> Water Body / Lake FTL (No Build Zone)</div>
            <div className="flex items-center gap-2"><span className="w-3.5 h-1.5 rounded-sm bg-[#DC2626] inline-block" /> Major Highway / Arterial Road RoW</div>
            <div className="flex items-center gap-2"><span className="w-3.5 h-3 rounded-sm bg-[#D97706] inline-block" /> Commercial Mall / Encroachment Buffer</div>
          </div>
          {/* Mobile Compact Inline Legend */}
          <div className="sm:hidden bg-white border-t border-borderwarm px-3 py-2 flex flex-wrap gap-x-3 gap-y-1 text-[10.5px] font-medium text-civic-900">
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#0284C7]" /> Water / FTL</span>
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-1.5 rounded-sm bg-[#DC2626]" /> Highway RoW</span>
            <span className="inline-flex items-center gap-1"><span className="w-2.5 h-2.5 rounded-sm bg-[#D97706]" /> Mall Buffer</span>
          </div>
        </div>

        {/* Right Side Rules & Restrictions Inspector Sidebar */}
        <aside className="lg:col-span-4 gov-card p-5 flex flex-col justify-between space-y-4">
          <div className="space-y-4">
            <div className="border-b border-borderwarm pb-3">
              <div className="flex items-center gap-2 flex-wrap">
                <span
                  className={`text-[10px] font-bold uppercase tracking-wider px-2.5 py-0.5 rounded text-white ${
                    selectedFeature.type === 'WATER_BODY'
                      ? 'bg-sky-700'
                      : selectedFeature.type === 'MAJOR_ROAD'
                      ? 'bg-red-700'
                      : 'bg-amber-600'
                  }`}
                >
                  {selectedFeature.type.replace('_', ' ')}
                </span>
                <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-red-50 text-red-900 border border-red-200">
                  {selectedFeature.restrictionLevel}
                </span>
              </div>
              <h2 className="font-serif text-xl font-bold text-civic-900 mt-1.5">
                {selectedFeature.name}
              </h2>
              <p className="text-[11px] font-semibold text-civic-800 mt-0.5">{activePreset.corporation}</p>
            </div>

            <div className="space-y-2.5 text-xs">
              <div className="p-3 rounded-lg bg-[#FAF8F1] border border-borderwarm">
                <p className="font-bold text-civic-800 uppercase text-[10px]">Measured Area / Right-of-Way</p>
                <p className="font-semibold text-ink mt-0.5">{selectedFeature.areaOrWidth}</p>
              </div>
              <div
                className={`p-3 rounded-lg border ${
                  selectedFeature.type === 'WATER_BODY'
                    ? 'bg-sky-50 border-sky-300 text-sky-950'
                    : selectedFeature.type === 'MAJOR_ROAD'
                    ? 'bg-red-50 border-red-300 text-red-950'
                    : 'bg-amber-50 border-amber-300 text-amber-950'
                }`}
              >
                <p className="font-bold uppercase text-[10px]">Mandatory Boundary / Buffer Rule</p>
                <p className="font-bold mt-0.5">{selectedFeature.bufferRule}</p>
              </div>
            </div>

            <div className="space-y-2">
              <p className="text-xs font-bold uppercase tracking-wider text-civic-900 flex items-center gap-1.5">
                <ShieldAlert className="w-4 h-4 text-red-700" />
                Building Constraints &amp; Buyer Warnings
              </p>
              <ul className="space-y-2 text-xs text-ink">
                {selectedFeature.rules.map((r) => (
                  <li key={r} className="p-2.5 rounded-lg bg-[#FAF8F1] border border-borderwarm flex items-start gap-2 leading-relaxed">
                    <AlertTriangle className="w-3.5 h-3.5 text-amber-700 shrink-0 mt-0.5" />
                    <span>{r}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>

          <div className="pt-3 border-t border-borderwarm space-y-2">
            <p className="text-[11px] font-mono text-muted">
              <strong>Governing Order:</strong> {selectedFeature.governingGO}
            </p>
            <div className="space-y-1 max-h-36 overflow-y-auto pr-1">
              <p className="text-[10.5px] font-bold uppercase text-civic-800">All Constraints in {activePreset.name}:</p>
              {activePreset.features.map((f) => (
                <button
                  key={f.id}
                  type="button"
                  onClick={() => setSelectedFeature(f)}
                  className={`w-full text-left px-2.5 py-1.5 rounded text-[11px] font-semibold flex items-center gap-2 transition ${
                    selectedFeature.id === f.id ? 'bg-civic-800 text-white' : 'hover:bg-civic-50 text-ink'
                  }`}
                >
                  <span
                    className={`w-2.5 h-2.5 rounded-full shrink-0 ${
                      f.type === 'WATER_BODY'
                        ? 'bg-sky-500'
                        : f.type === 'MAJOR_ROAD'
                        ? 'bg-red-500'
                        : 'bg-amber-500'
                    }`}
                  />
                  <span className="truncate">{f.name}</span>
                </button>
              ))}
            </div>
          </div>
        </aside>
      </div>
    </div>
  );
};
