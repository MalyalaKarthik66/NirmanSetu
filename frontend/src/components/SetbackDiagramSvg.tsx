import React, { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import { Box, Compass, Layers, MapPin, Navigation } from 'lucide-react';
import type { VisualMapGeometry } from '../types';

type MapMode = 'SATELLITE' | 'STREET' | 'MODEL_3D';

export const SetbackDiagramSvg: React.FC<{ geom: VisualMapGeometry }> = ({ geom }) => {
  const [mode, setMode] = useState<MapMode>('SATELLITE');
  const [yaw, setYaw] = useState<number>(38);
  const [pitch, setPitch] = useState<number>(58);
  const mapElRef = useRef<HTMLDivElement>(null);
  const mapObjRef = useRef<L.Map | null>(null);

  const lat = geom.latitude ?? 17.44012;
  const lng = geom.longitude ?? 78.34892;
  const locality = geom.locality_name || 'Hyderabad Site';
  const allOk = geom.front_ok && geom.rear_ok && geom.side1_ok && geom.side2_ok && geom.buffer_ok;

  useEffect(() => {
    if (mode === 'MODEL_3D' || !mapElRef.current) return;

    if (mapObjRef.current) {
      mapObjRef.current.remove();
      mapObjRef.current = null;
    }

    const map = L.map(mapElRef.current, {
      center: [lat, lng],
      zoom: 19,
      maxZoom: 21,
      minZoom: 12,
      scrollWheelZoom: true,
    });
    mapObjRef.current = map;

    const tileUrl =
      mode === 'SATELLITE'
        ? 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}'
        : 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png';

    const attr =
      mode === 'SATELLITE'
        ? 'Tiles &copy; Esri World Imagery | NirmanSetu DGPS Overlay'
        : '&copy; OpenStreetMap contributors | NirmanSetu GIS';

    L.tileLayer(tileUrl, { attribution: attr, maxZoom: 21 }).addTo(map);

    if (mode === 'SATELLITE') {
      L.tileLayer(
        'https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}',
        { maxZoom: 21, opacity: 0.75 }
      ).addTo(map);
    }

    // 1. Gross Plot Boundary Polygon
    const plotPts: L.LatLngExpression[] =
      geom.plot_corners_latlng && geom.plot_corners_latlng.length === 4
        ? (geom.plot_corners_latlng as [number, number][])
        : [
            [lat + 0.00011, lng - 0.0001],
            [lat + 0.00011, lng + 0.0001],
            [lat - 0.00011, lng + 0.0001],
            [lat - 0.00011, lng - 0.0001],
          ];

    const plotPoly = L.polygon(plotPts, {
      color: '#F59E0B',
      weight: 3,
      fillColor: '#10B981',
      fillOpacity: 0.22,
    }).addTo(map);
    plotPoly.bindPopup(
      `<strong>Gross Plot Boundary</strong><br/>Width: ${geom.plot_width_m.toFixed(1)}m × Depth: ${geom.plot_depth_m.toFixed(1)}m<br/>Approach Road: ${geom.road_width_m.toFixed(1)}m<br/>WGS84: ${lat.toFixed(6)}°N, ${lng.toFixed(6)}°E`
    );

    // 2. Road Widening Deduction Strip (if applicable)
    if (geom.road_widening_corners_latlng && geom.road_widening_corners_latlng.length === 4) {
      L.polygon(geom.road_widening_corners_latlng as [number, number][], {
        color: '#DC2626',
        weight: 2,
        dashArray: '5,4',
        fillColor: '#EF4444',
        fillOpacity: 0.42,
      })
        .addTo(map)
        .bindPopup(`<strong>Master Plan Road-Widening Strip</strong><br/>Depth: ${geom.road_widening_depth_m.toFixed(2)}m`);
    }

    // 3. Required Statutory Setback Envelope
    if (geom.req_envelope_corners_latlng && geom.req_envelope_corners_latlng.length === 4) {
      L.polygon(geom.req_envelope_corners_latlng as [number, number][], {
        color: '#FFFFFF',
        weight: 2,
        dashArray: '6,4',
        fillOpacity: 0,
      })
        .addTo(map)
        .bindPopup(
          `<strong>Permissible Statutory Envelope</strong><br/>Req Front: ${geom.req_front_setback_m}m | Rear: ${geom.req_rear_setback_m}m<br/>Req Sides: ${geom.req_side1_setback_m}m / ${geom.req_side2_setback_m}m`
        );
    }

    // 4. Proposed Building Footprint
    if (geom.building_corners_latlng && geom.building_corners_latlng.length === 4) {
      L.polygon(geom.building_corners_latlng as [number, number][], {
        color: allOk ? '#065F46' : '#991B1B',
        weight: 2.5,
        fillColor: allOk ? '#059669' : '#DC2626',
        fillOpacity: 0.52,
      })
        .addTo(map)
        .bindPopup(
          `<strong>Proposed Building Footprint</strong><br/>Height: ${geom.proposed_height_m.toFixed(1)}m | Floors: ${geom.above_ground_floors ?? '—'}<br/>Prop Front: ${geom.prop_front_setback_m}m | Rear: ${geom.prop_rear_setback_m}m`
        );
    }

    // 5. Corner DGPS Pins (NW, NE, SE, SW)
    const labels = ['NW Pillar', 'NE Pillar', 'SE Pillar', 'SW Pillar'];
    plotPts.forEach((pt, idx) => {
      const [plat, plng] = pt as [number, number];
      L.circleMarker(pt, {
        radius: 5,
        color: '#FFFFFF',
        weight: 1.5,
        fillColor: '#F59E0B',
        fillOpacity: 1,
      })
        .addTo(map)
        .bindTooltip(`${labels[idx]}: ${plat.toFixed(5)}, ${plng.toFixed(5)}`, { direction: 'top' });
    });

    // 6. Center Site Marker Pin
    const pinIcon = L.divIcon({
      className: 'custom-site-pin',
      html: `<div style="width:18px;height:18px;background:#14261E;border:3px solid #F59E0B;border-radius:999px;box-shadow:0 2px 8px rgba(0,0,0,0.45);"></div>`,
      iconSize: [18, 18],
      iconAnchor: [9, 9],
    });
    L.marker([lat, lng], { icon: pinIcon })
      .addTo(map)
      .bindPopup(`<strong>${locality} Verified Site Pin</strong><br/>Lat: ${lat.toFixed(6)}°N<br/>Lng: ${lng.toFixed(6)}°E`);

    map.fitBounds(plotPoly.getBounds().pad(0.65));

    return () => {
      map.remove();
      mapObjRef.current = null;
    };
  }, [mode, lat, lng, locality, geom, allOk]);

  // 3D Isometric Geometry Ratios
  const floors = Math.max(1, geom.above_ground_floors || Math.round(geom.proposed_height_m / 3.0));
  const plotPxW = 240;
  const plotPxD = Math.max(140, Math.min(260, (geom.plot_depth_m / Math.max(geom.plot_width_m, 1)) * plotPxW));
  const scaleX = plotPxW / Math.max(geom.plot_width_m, 1);
  const scaleY = plotPxD / Math.max(geom.plot_depth_m, 1);
  const bLeft = Math.min(plotPxW * 0.3, geom.prop_side1_setback_m * scaleX);
  const bRight = Math.min(plotPxW * 0.3, geom.prop_side2_setback_m * scaleX);
  const bBack = Math.min(plotPxD * 0.3, geom.prop_rear_setback_m * scaleY);
  const bFront = Math.min(plotPxD * 0.3, geom.prop_front_setback_m * scaleY);
  const bW = Math.max(60, plotPxW - bLeft - bRight);
  const bD = Math.max(60, plotPxD - bBack - bFront);
  const bH = Math.max(36, Math.min(185, geom.proposed_height_m * 3.4));

  return (
    <div className="bg-white border border-borderwarm rounded-xl overflow-hidden shadow-sm">
      {/* Toolbar Header */}
      <div className="px-4 py-3 bg-[#FAF8F1] border-b border-borderwarm flex flex-wrap items-center justify-between gap-2.5">
        <div className="flex items-center gap-2 text-xs">
          <MapPin className="w-4 h-4 text-amber-700" />
          <span className="font-bold text-civic-900">Real Geo-Satellite Site &amp; Setback Map:</span>
          <span className="font-mono text-[11px] bg-civic-100 text-civic-900 px-2 py-0.5 rounded font-semibold">
            {lat.toFixed(6)}° N, {lng.toFixed(6)}° E
          </span>
          <span className="text-[11px] text-muted hidden sm:inline">({locality})</span>
        </div>

        <div className="flex items-center gap-1 bg-white border border-borderwarm rounded-lg p-0.5">
          {[
            { id: 'SATELLITE' as MapMode, label: 'Satellite View', icon: <Layers className="w-3.5 h-3.5" /> },
            { id: 'STREET' as MapMode, label: 'Street / GIS', icon: <Navigation className="w-3.5 h-3.5" /> },
            { id: 'MODEL_3D' as MapMode, label: '3D Envelope', icon: <Box className="w-3.5 h-3.5" /> },
          ].map((btn) => (
            <button
              key={btn.id}
              type="button"
              onClick={() => setMode(btn.id)}
              className={`px-2.5 py-1.5 rounded-md text-xs font-bold inline-flex items-center gap-1.5 transition ${
                mode === btn.id ? 'bg-civic-800 text-white' : 'text-civic-900 hover:bg-civic-50'
              }`}
            >
              {btn.icon}
              {btn.label}
            </button>
          ))}
        </div>
      </div>

      {/* Interactive Real Map OR 3D Isometric Extruded Model */}
      {mode !== 'MODEL_3D' ? (
        <div className="relative">
          <div ref={mapElRef} className="w-full h-[380px] z-0" />
          <div className="absolute bottom-3 left-3 z-[400] bg-white/95 backdrop-blur border border-borderwarm rounded-lg p-2.5 shadow-md text-[10.5px] space-y-1">
            <p className="font-bold text-civic-900 uppercase tracking-wider flex items-center gap-1">
              <Compass className="w-3 h-3 text-amber-700" /> DGPS Overlay Legend
            </p>
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded-sm border-2 border-amber-500 bg-emerald-500/20 inline-block" />
              <span>Gross Plot Boundary (4 Corner Pins)</span>
            </div>
            <div className="flex items-center gap-2">
              <span className="w-3 h-3 rounded-sm border border-dashed border-gray-700 bg-transparent inline-block" />
              <span>Permissible Setback Envelope</span>
            </div>
            <div className="flex items-center gap-2">
              <span
                className={`w-3 h-3 rounded-sm inline-block ${allOk ? 'bg-emerald-600' : 'bg-red-600'}`}
              />
              <span>Proposed Building Footprint ({allOk ? 'Compliant' : 'Violation'})</span>
            </div>
          </div>
        </div>
      ) : (
        <div className="bg-gradient-to-b from-[#0F241A] to-[#1D3B2C] p-6 text-white space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3 text-xs">
            <div>
              <p className="font-bold text-amber-300 uppercase tracking-wider">
                Interactive 3D Proposed Massing &amp; Setback Envelope
              </p>
              <p className="text-[11px] text-[#C9E0D3]">
                Proposed Height: <strong>{geom.proposed_height_m.toFixed(1)} m</strong> ({floors} Floors
                {geom.has_stilt ? ' + Stilt' : ''}
                {geom.has_podium ? ` + ${geom.podium_floors} Podium` : ''})
                {geom.permissible_height_cap_m ? ` • Cap: ${geom.permissible_height_cap_m.toFixed(1)} m` : ''}
              </p>
            </div>
            <div className="flex items-center gap-4">
              <label className="flex items-center gap-2 text-[11px]">
                Rotate:
                <input
                  type="range"
                  min={-65}
                  max={65}
                  value={yaw}
                  onChange={(e) => setYaw(Number(e.target.value))}
                  className="accent-amber-500 w-24"
                />
              </label>
              <label className="flex items-center gap-2 text-[11px]">
                Tilt:
                <input
                  type="range"
                  min={25}
                  max={72}
                  value={pitch}
                  onChange={(e) => setPitch(Number(e.target.value))}
                  className="accent-amber-500 w-24"
                />
              </label>
            </div>
          </div>

          <div className="h-[310px] flex items-center justify-center overflow-hidden" style={{ perspective: '950px' }}>
            <div
              className="relative transition-transform duration-150"
              style={{
                width: `${plotPxW}px`,
                height: `${plotPxD}px`,
                transformStyle: 'preserve-3d',
                transform: `rotateX(${pitch}deg) rotateZ(${yaw}deg)`,
                backgroundColor: 'rgba(16, 185, 129, 0.20)',
                border: '3px solid #F59E0B',
                boxShadow: '0 24px 55px rgba(0,0,0,0.45)',
              }}
            >
              {/* Approach Road Strip */}
              <div
                style={{
                  position: 'absolute',
                  left: '-24px',
                  right: '-24px',
                  bottom: '-34px',
                  height: '32px',
                  background: '#334155',
                  borderTop: '2px dashed #FBBF24',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontSize: '10px',
                  fontWeight: 700,
                  color: '#E2E8F0',
                }}
              >
                APPROACH ROAD ({geom.road_width_m.toFixed(1)}m)
              </div>

              {/* Extruded 3D Building Block */}
              <div
                style={{
                  position: 'absolute',
                  left: `${bLeft}px`,
                  top: `${bBack}px`,
                  width: `${bW}px`,
                  height: `${bD}px`,
                  transformStyle: 'preserve-3d',
                }}
              >
                {/* Roof Face */}
                <div
                  style={{
                    position: 'absolute',
                    inset: 0,
                    background: allOk
                      ? 'linear-gradient(135deg, #10B981, #047857)'
                      : 'linear-gradient(135deg, #EF4444, #991B1B)',
                    border: '2px solid #FEF3C7',
                    transform: `translateZ(${bH}px)`,
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    justifyContent: 'center',
                    fontWeight: 700,
                    fontSize: '11px',
                    color: '#FFFFFF',
                    textShadow: '0 1px 2px rgba(0,0,0,0.6)',
                  }}
                >
                  <span>{geom.proposed_height_m.toFixed(1)} m</span>
                  <span style={{ fontSize: '9px', opacity: 0.9 }}>{floors} Flr</span>
                </div>

                {/* Front Wall Face */}
                <div
                  style={{
                    position: 'absolute',
                    left: 0,
                    bottom: 0,
                    width: `${bW}px`,
                    height: `${bH}px`,
                    background: allOk ? 'rgba(5, 150, 105, 0.85)' : 'rgba(220, 38, 38, 0.85)',
                    border: '1px solid rgba(255,255,255,0.45)',
                    transformOrigin: 'bottom center',
                    transform: 'rotateX(-90deg)',
                    backgroundImage:
                      'repeating-linear-gradient(to top, rgba(255,255,255,0.18) 0px, rgba(255,255,255,0.18) 1px, transparent 1px, transparent 12px)',
                  }}
                />
                {/* Right Side Wall Face */}
                <div
                  style={{
                    position: 'absolute',
                    right: 0,
                    top: 0,
                    width: `${bH}px`,
                    height: `${bD}px`,
                    background: allOk ? 'rgba(6, 95, 70, 0.92)' : 'rgba(153, 27, 27, 0.92)',
                    border: '1px solid rgba(255,255,255,0.35)',
                    transformOrigin: 'right center',
                    transform: 'rotateY(90deg)',
                    backgroundImage:
                      'repeating-linear-gradient(to left, rgba(255,255,255,0.14) 0px, rgba(255,255,255,0.14) 1px, transparent 1px, transparent 12px)',
                  }}
                />
                {/* Left Side Wall Face */}
                <div
                  style={{
                    position: 'absolute',
                    left: 0,
                    top: 0,
                    width: `${bH}px`,
                    height: `${bD}px`,
                    background: allOk ? 'rgba(4, 120, 87, 0.88)' : 'rgba(185, 28, 28, 0.88)',
                    border: '1px solid rgba(255,255,255,0.35)',
                    transformOrigin: 'left center',
                    transform: 'rotateY(-90deg)',
                  }}
                />
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Structured Setback Verification Metrics Strip */}
      <div className="px-4 py-3 bg-[#FAF8F1] border-t border-borderwarm grid grid-cols-2 sm:grid-cols-5 gap-2.5 text-[11px]">
        {[
          { label: 'Front Setback', req: geom.req_front_setback_m, prop: geom.prop_front_setback_m, ok: geom.front_ok },
          { label: 'Rear Setback', req: geom.req_rear_setback_m, prop: geom.prop_rear_setback_m, ok: geom.rear_ok },
          { label: 'Side-1 Setback', req: geom.req_side1_setback_m, prop: geom.prop_side1_setback_m, ok: geom.side1_ok },
          { label: 'Side-2 Setback', req: geom.req_side2_setback_m, prop: geom.prop_side2_setback_m, ok: geom.side2_ok },
          {
            label: 'Water Buffer',
            req: geom.required_water_buffer_m,
            prop: geom.provided_water_buffer_m,
            ok: geom.buffer_ok,
          },
        ].map((item) => (
          <div
            key={item.label}
            className={`px-2.5 py-1.5 rounded-lg border ${
              item.ok ? 'bg-emerald-50 border-emerald-300 text-emerald-900' : 'bg-red-50 border-red-300 text-red-900'
            }`}
          >
            <p className="font-bold text-[10px] uppercase">{item.label}</p>
            <p className="font-mono font-semibold">
              {item.prop.toFixed(1)}m / {item.req.toFixed(1)}m {item.ok ? '✓' : '✗'}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
};
