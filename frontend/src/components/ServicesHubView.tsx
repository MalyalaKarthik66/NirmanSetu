import React from 'react';
import {
  ArrowRight,
  Bot,
  CheckCircle2,
  Crosshair,
  FileCheck2,
  FileUp,
  Map,
  Newspaper,
  Scale,
} from 'lucide-react';
import type { PortalRoute } from './GovHeader';

interface ServicesHubViewProps {
  onNavigate: (route: PortalRoute) => void;
  onOpenChat: () => void;
  hasReport: boolean;
}

export const ServicesHubView: React.FC<ServicesHubViewProps> = ({
  onNavigate,
  onOpenChat,
  hasReport,
}) => {
  return (
    <div className="space-y-8">
      <div className="gov-card p-6 sm:p-8 border-l-4 border-l-civic-800 flex flex-wrap items-center justify-between gap-4">
        <div className="max-w-3xl space-y-1.5">
          <p className="text-xs font-bold uppercase tracking-wider text-amber-700">
            Government of Telangana • Citizen Digital Services Catalogue (4 Active Services)
          </p>
          <h1 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900">
            MA&amp;UD Online Urban Planning, GIS &amp; Regulatory Services
          </h1>
          <p className="text-xs sm:text-sm text-muted leading-relaxed">
            Access pre-submission building plan scrutiny, daily 60–100 word statutory G.O. news, Telangana district &amp;
            municipal GIS jurisdiction maps, and local site constraint checking for water bodies, highways, and malls.
          </p>
        </div>

        {hasReport && (
          <button
            type="button"
            onClick={() => onNavigate('REPORT')}
            className="btn-civic px-4 py-2.5 text-xs inline-flex items-center gap-2"
          >
            <FileCheck2 className="w-4 h-4" />
            View Active Compliance Audit Report &rarr;
          </button>
        )}
      </div>

      {/* 4 Active Citizen Services (2x2 Grid) */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Service 01 */}
        <div className="gov-card p-6 border-t-4 border-t-civic-800 flex flex-col justify-between space-y-5">
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="font-mono text-xs font-bold px-2.5 py-0.5 rounded bg-civic-800 text-white">
                SERVICE 01
              </span>
              <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-emerald-100 text-emerald-900">
                ACTIVE ONLINE
              </span>
            </div>
            <h2 className="font-serif text-xl font-bold text-civic-900">
              Pre-Submission Building Plan &amp; Multi-PDF Verification
            </h2>
            <p className="text-xs sm:text-sm text-muted leading-relaxed">
              Upload your ownership, survey, architectural plan, structural stability, and NOC PDFs. NirmanSetu verifies
              every parameter against G.O.168, G.O.95, Fire Circular 3455/MSB/2026 &amp; HYDRAA FTL norms.
            </p>
            <ul className="space-y-1.5 text-xs text-ink">
              {[
                '3-Layer Hybrid Extraction from Authentic Multi-Page Municipal PDFs',
                'Real Esri Satellite, Street GIS & Interactive 3D Envelope Map',
                'Mandatory TDR, 10% Mortgage & Statutory Fee Breakdown',
                'Downloadable Official Pre-Scrutiny PDF Dossier',
              ].map((b) => (
                <li key={b} className="flex items-center gap-2">
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700 shrink-0" />
                  <span>{b}</span>
                </li>
              ))}
            </ul>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('UPLOAD')}
            className="btn-civic w-full py-3 px-4 text-xs sm:text-sm inline-flex items-center justify-center gap-2"
          >
            <FileUp className="w-4 h-4" />
            Launch Document Upload &amp; Verification
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>

        {/* Service 02 */}
        <div className="gov-card p-6 border-t-4 border-t-amber-600 flex flex-col justify-between space-y-5">
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="font-mono text-xs font-bold px-2.5 py-0.5 rounded bg-amber-600 text-white">
                SERVICE 02
              </span>
              <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-amber-100 text-amber-900">
                ACTIVE • DAILY FEED
              </span>
            </div>
            <h2 className="font-serif text-xl font-bold text-civic-900">
              Daily Construction, G.O. &amp; Civic Rules Short News Feed
            </h2>
            <p className="text-xs sm:text-sm text-muted leading-relaxed">
              Short, factual 60–100 word daily news cards modeled for quick citizen and architect awareness—covering
              newly issued MA&amp;UD G.O.s, CURE corporation updates, HYDRAA buffers, and RERA/IGRS advisories.
            </p>
            <ul className="space-y-1.5 text-xs text-ink">
              {[
                'Crisp 60–100 Word Digest Cards (~25 sec read)',
                'One-Click Previous / Next Story Flipping (+ Arrow Keys)',
                'Filter by G.O.s, HYDRAA, Fire/AAI, Green Norms & RERA',
                'Auto-Prepends Live Scraped Extraordinary Gazette Orders',
              ].map((b) => (
                <li key={b} className="flex items-center gap-2">
                  <CheckCircle2 className="w-3.5 h-3.5 text-amber-700 shrink-0" />
                  <span>{b}</span>
                </li>
              ))}
            </ul>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('NEWS')}
            className="w-full py-3 px-4 rounded-lg bg-amber-600 hover:bg-amber-700 text-white font-bold text-xs sm:text-sm inline-flex items-center justify-center gap-2 transition"
          >
            <Newspaper className="w-4 h-4" />
            Open Daily Short News Reader
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>

        {/* Service 03 */}
        <div className="gov-card p-6 border-t-4 border-t-sky-700 flex flex-col justify-between space-y-5">
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="font-mono text-xs font-bold px-2.5 py-0.5 rounded bg-sky-700 text-white">
                SERVICE 03
              </span>
              <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-sky-100 text-sky-900">
                ACTIVE • LIVE GIS
              </span>
            </div>
            <h2 className="font-serif text-xl font-bold text-civic-900">
              Telangana District, CURE Municipality &amp; Water-Body GIS Map
            </h2>
            <p className="text-xs sm:text-sm text-muted leading-relaxed">
              Explore Telangana district jurisdictions and zoom into Hyderabad to reveal color-coded boundaries for
              GHMC Core, Cyberabad MC, Malkajgiri MC, HMDA ORR corridor, and notified lake FTL buffer polygons.
            </p>
            <ul className="space-y-1.5 text-xs text-ink">
              {[
                'Full Telangana State District Boundary Overlays',
                'Zoom-Aware Hyderabad Municipal Corporation Divisions',
                'Blue Notified Lake FTL & 30m Zero-Construction Buffers',
                'Click Any Region for Sanctioning Authority & Governing G.O.',
              ].map((b) => (
                <li key={b} className="flex items-center gap-2">
                  <CheckCircle2 className="w-3.5 h-3.5 text-sky-700 shrink-0" />
                  <span>{b}</span>
                </li>
              ))}
            </ul>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('MAP_TELANGANA')}
            className="w-full py-3 px-4 rounded-lg bg-sky-700 hover:bg-sky-800 text-white font-bold text-xs sm:text-sm inline-flex items-center justify-center gap-2 transition"
          >
            <Map className="w-4 h-4" />
            Launch Telangana Jurisdiction GIS Map
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>

        {/* Service 04 */}
        <div className="gov-card p-6 border-t-4 border-t-emerald-700 flex flex-col justify-between space-y-5">
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="font-mono text-xs font-bold px-2.5 py-0.5 rounded bg-emerald-700 text-white">
                SERVICE 04
              </span>
              <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-emerald-100 text-emerald-900">
                ACTIVE • LIVE GPS
              </span>
            </div>
            <h2 className="font-serif text-xl font-bold text-civic-900">
              Local Site Constraints Map (Water Bodies, Highways &amp; Malls)
            </h2>
            <p className="text-xs sm:text-sm text-muted leading-relaxed">
              Pre-purchase site check centered on L.B. Nagar, Gachibowli, Madhapur, or your live device GPS. Click any
              water body, highway, or mall to read exact no-build restrictions and setbacks in the right sidebar.
            </p>
            <ul className="space-y-1.5 text-xs text-ink">
              {[
                'Device GPS "Use My Current Location" Pinning',
                'Blue Water Bodies / Lakes with 30m & 9m FTL Buffers',
                'Red Highways & Arterial Roads with RoW Surrender Rules',
                'Amber Commercial Malls with Encroachment & Traffic NOC Alerts',
              ].map((b) => (
                <li key={b} className="flex items-center gap-2">
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700 shrink-0" />
                  <span>{b}</span>
                </li>
              ))}
            </ul>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('MAP_LOCALITY')}
            className="w-full py-3 px-4 rounded-lg bg-emerald-700 hover:bg-emerald-800 text-white font-bold text-xs sm:text-sm inline-flex items-center justify-center gap-2 transition"
          >
            <Crosshair className="w-4 h-4" />
            Launch Local Site Constraint Explorer
            <ArrowRight className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* Supporting Statutory Desks */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        <div className="gov-card p-5 flex items-center justify-between gap-4">
          <div className="space-y-1">
            <h3 className="font-serif text-lg font-bold text-civic-900 flex items-center gap-2">
              <Scale className="w-5 h-5 text-civic-800" />
              Town Planning Officer Statutory Escalation Desk
            </h3>
            <p className="text-xs text-muted">
              Inspect non-standard or ambiguous applications routed for human Town Planning Officer adjudication.
            </p>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('OFFICER')}
            className="btn-outline-civic px-4 py-2 text-xs shrink-0"
          >
            Open Desk &rarr;
          </button>
        </div>

        <div className="gov-card p-5 flex items-center justify-between gap-4">
          <div className="space-y-1">
            <h3 className="font-serif text-lg font-bold text-civic-900 flex items-center gap-2">
              <Bot className="w-5 h-5 text-amber-700" />
              24&times;7 RAG Statutory Rule &amp; G.O. Query Assistant
            </h3>
            <p className="text-xs text-muted">
              Ask natural-language questions on setbacks, road-widening TDR concessions, Fire NOCs, or why a check failed.
            </p>
          </div>
          <button
            type="button"
            onClick={onOpenChat}
            className="btn-civic px-4 py-2 text-xs shrink-0"
          >
            Ask AI &rarr;
          </button>
        </div>
      </div>
    </div>
  );
};
