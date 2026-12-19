import React from 'react';
import {
  ArrowRight,
  Bot,
  CheckCircle2,
  Clock,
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
      {/* Header Banner */}
      <div className="gov-card p-6 sm:p-8 border-l-4 border-l-civic-800 flex flex-wrap items-center justify-between gap-4">
        <div className="max-w-3xl space-y-1.5">
          <p className="text-xs font-bold uppercase tracking-wider text-amber-700">
            Government of Telangana • Citizen Digital Services Catalogue
          </p>
          <h1 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900">
            MA&amp;UD Online Urban Planning &amp; Regulatory Services
          </h1>
          <p className="text-xs sm:text-sm text-muted leading-relaxed">
            Access pre-submission building plan scrutiny, daily 60–100 word statutory G.O. &amp; construction updates,
            town planning officer escalation, and upcoming GIS parcel intelligence services.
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

      {/* Primary 3 Citizen Services */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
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
              Pre-Submission Building Plan &amp; Multi-PDF Compliance Verification
            </h2>
            <p className="text-xs sm:text-sm text-muted leading-relaxed">
              Upload your ownership, survey, architectural plan, structural stability, and NOC PDFs. NirmanSetu verifies
              every parameter against G.O.Ms.No. 168, G.O.Ms.No. 95, Fire Circular 3455/MSB/2026, and HYDRAA FTL norms.
            </p>
            <ul className="space-y-1.5 pt-1 text-xs text-ink">
              {[
                '3-Layer Hybrid PDF Parameter Extraction',
                'Interactive 2D SVG Setback & Road-Widening Blueprint',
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
            <ul className="space-y-1.5 pt-1 text-xs text-ink">
              {[
                'Crisp 60–100 Word Digest Cards (~25 sec read)',
                'One-Click Previous / Next Story Flipping',
                'Filter by G.O.s, HYDRAA, Fire/AAI, Green Norms & RERA',
                'Live Synced with Extraordinary e-Gazette Notifications',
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

        {/* Service 03 (Upcoming Maps Module) */}
        <div className="gov-card-warm p-6 border-t-4 border-t-civic-600 flex flex-col justify-between space-y-5">
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="font-mono text-xs font-bold px-2.5 py-0.5 rounded bg-civic-700 text-white">
                SERVICE 03
              </span>
              <span className="text-[11px] font-bold px-2.5 py-0.5 rounded-full bg-civic-100 text-civic-900 inline-flex items-center gap-1">
                <Clock className="w-3 h-3" /> SCHEDULED ROLLOUT
              </span>
            </div>
            <h2 className="font-serif text-xl font-bold text-civic-900">
              GIS Cadastral, Master Plan &amp; Zone Intelligence Maps
            </h2>
            <p className="text-xs sm:text-sm text-muted leading-relaxed">
              Interactive map-based plot inspection overlaying HMDA/GHMC Master Plan land-use zoning, road-widening
              right-of-way corridors, HYDRAA notified lake FTL contours, and Airport CCZM height grids.
            </p>
            <ul className="space-y-1.5 pt-1 text-xs text-muted">
              {[
                'Survey / Plot Parcel GIS Pinpoint Search',
                'Master Plan R1–R4, Commercial & Conservation Layers',
                'Automated Lake FTL & Nala Distance Measurement',
                'AAI Colour-Coded Elevation Ceiling Lookup',
              ].map((b) => (
                <li key={b} className="flex items-center gap-2">
                  <Map className="w-3.5 h-3.5 text-civic-700 shrink-0" />
                  <span>{b}</span>
                </li>
              ))}
            </ul>
          </div>

          <div className="w-full py-3 px-4 rounded-lg bg-white border border-borderwarm text-center text-xs font-bold text-civic-800">
            GIS Map Module Provisioned for Upcoming Integration
          </div>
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
              Inspect non-standard or ambiguous applications routed for human Town Planning Officer adjudication instead of automated guessing.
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
              Ask natural-language questions on setbacks, road-widening TDR concessions, Fire NOCs, or why a specific check failed.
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
