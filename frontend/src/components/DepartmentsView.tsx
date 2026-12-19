import { GAZETTE_URL } from '../siteConfig';
import React, { useState } from 'react';
import {
  ArrowLeft,
  ArrowRight,
  Building2,
  CheckCircle2,
  ExternalLink,
  FileText,
  FileUp,
  MapPin,
  Phone,
  Search,
  ShieldCheck,
} from 'lucide-react';
import { TELANGANA_DEPARTMENTS, type GovDepartmentInfo } from '../data/govDepartmentsData';
import type { PortalRoute } from './GovHeader';

interface DepartmentsViewProps {
  selectedSlug: string | null;
  onSelectDepartment: (slug: string | null) => void;
  onNavigate: (route: PortalRoute) => void;
}

export const DepartmentsView: React.FC<DepartmentsViewProps> = ({
  selectedSlug,
  onSelectDepartment,
  onNavigate,
}) => {
  const [query, setQuery] = useState('');
  const [groupFilter, setGroupFilter] = useState<'ALL' | 'URBAN' | 'ALLIED'>('ALL');

  const activeDept: GovDepartmentInfo | undefined = selectedSlug
    ? TELANGANA_DEPARTMENTS.find((d) => d.slug === selectedSlug)
    : undefined;

  // DEDICATED DEPARTMENT INFORMATION & STATUTORY AMENDMENTS PAGE
  if (activeDept) {
    return (
      <div className="space-y-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <button
            type="button"
            onClick={() => onSelectDepartment(null)}
            className="btn-outline-civic px-3.5 py-2 text-xs inline-flex items-center gap-1.5"
          >
            <ArrowLeft className="w-3.5 h-3.5" />
            Back to All 18 Telangana Departments
          </button>

          <div className="flex flex-wrap items-center gap-2.5">
            <button
              type="button"
              onClick={() => onNavigate('UPLOAD')}
              className="btn-civic px-4 py-2 text-xs inline-flex items-center gap-1.5"
            >
              <FileUp className="w-3.5 h-3.5" />
              Verify Plan Under {activeDept.code} Rules
            </button>
            <a
              href={activeDept.officialPortalUrl}
              target="_blank"
              rel="noreferrer"
              className="px-4 py-2 rounded-lg bg-amber-600 hover:bg-amber-700 text-white text-xs font-bold inline-flex items-center gap-1.5 transition"
            >
              Official {activeDept.code} Portal
              <ExternalLink className="w-3.5 h-3.5" />
            </a>
          </div>
        </div>

        {/* Official Department Crest Banner */}
        <div className="rounded-2xl bg-civic-900 text-white p-6 sm:p-8 border-b-4 border-amber-500 shadow-md">
          <div className="flex flex-col md:flex-row md:items-center justify-between gap-6">
            <div className="space-y-2 max-w-3xl">
              <div className="flex flex-wrap items-center gap-2">
                <span className="px-2.5 py-0.5 rounded bg-amber-500 text-civic-900 font-mono text-xs font-bold">
                  {activeDept.code}
                </span>
                <span className="text-xs font-semibold text-amber-300">
                  {activeDept.group}
                </span>
              </div>
              <h1 className="font-serif text-2xl sm:text-3xl font-bold text-white leading-snug">
                {activeDept.name}
              </h1>
              <p className="text-sm text-[#A7F3D0] font-semibold">{activeDept.teluguName}</p>
              <p className="text-xs sm:text-sm text-[#D6E8DD] pt-1">{activeDept.ministryPortfolio}</p>
            </div>

            <div className="bg-civic-800/90 border border-civic-600 rounded-xl p-4 space-y-2 text-xs shrink-0 md:w-80">
              <div className="flex items-start gap-2">
                <MapPin className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" />
                <span>
                  <strong className="text-white block">Headquarters:</strong>
                  <span className="text-[#D6E8DD]">{activeDept.headquarters}</span>
                </span>
              </div>
              <div className="flex items-center gap-2 pt-1 border-t border-civic-700">
                <Phone className="w-4 h-4 text-amber-400 shrink-0" />
                <span>
                  <strong className="text-white">Helpline:</strong>{' '}
                  <span className="font-mono text-amber-300">{activeDept.helpline}</span>
                </span>
              </div>
            </div>
          </div>
        </div>

        {/* Mandate & Role in Building Plan Scrutiny */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <div className="lg:col-span-7 space-y-6">
            <div className="gov-card p-6 space-y-3">
              <h2 className="font-serif text-xl font-bold text-civic-900 border-b border-borderwarm pb-2">
                1. Administrative Mandate &amp; Jurisdiction
              </h2>
              <p className="text-sm text-ink leading-relaxed text-justify">
                {activeDept.mandateSummary}
              </p>
            </div>

            <div className="gov-card p-6 space-y-3 border-l-4 border-l-civic-800">
              <h2 className="font-serif text-xl font-bold text-civic-900 border-b border-borderwarm pb-2 flex items-center gap-2">
                <ShieldCheck className="w-5 h-5 text-civic-800" />
                2. Role in Building Plan Sanction &amp; NOC Scrutiny
              </h2>
              <p className="text-sm text-ink leading-relaxed text-justify">
                {activeDept.roleInBuildingPermits}
              </p>
            </div>

            {/* Statutory Acts, G.O.s & Amendment Rules */}
            <div className="gov-card p-6 space-y-4">
              <h2 className="font-serif text-xl font-bold text-civic-900 border-b border-borderwarm pb-2 flex items-center gap-2">
                <FileText className="w-5 h-5 text-amber-700" />
                3. Governing Acts, Government Orders &amp; Recent Amendments
              </h2>
              <div className="space-y-3">
                {activeDept.keyActsAndAmendments.map((act) => (
                  <div key={act.ref} className="p-4 rounded-xl bg-[#FAF8F1] border border-borderwarm space-y-1.5">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span className="font-mono text-xs font-bold text-civic-900 bg-civic-100 px-2.5 py-0.5 rounded">
                        {act.ref}
                      </span>
                      <span className="font-mono text-xs font-semibold text-amber-800">
                        Year: {act.year}
                      </span>
                    </div>
                    <p className="text-xs sm:text-sm text-ink leading-relaxed">{act.summary}</p>
                  </div>
                ))}
              </div>
            </div>
          </div>

          {/* Right Sidebar: Citizen Services & Quick Department Switcher */}
          <div className="lg:col-span-5 space-y-6">
            <div className="gov-card p-6 space-y-3.5">
              <h3 className="font-serif text-lg font-bold text-civic-900 border-b border-borderwarm pb-2">
                Citizen Services &amp; Clearances
              </h3>
              <ul className="space-y-2.5">
                {activeDept.citizenServices.map((srv) => (
                  <li key={srv} className="flex items-start gap-2.5 text-xs sm:text-sm text-ink">
                    <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0 mt-0.5" />
                    <span>{srv}</span>
                  </li>
                ))}
              </ul>
              <div className="pt-3 border-t border-borderwarm flex flex-col gap-2">
                <button
                  type="button"
                  onClick={() => onNavigate('UPLOAD')}
                  className="btn-civic w-full py-2.5 px-4 text-xs inline-flex items-center justify-center gap-2"
                >
                  Run Pre-Scrutiny Check Now <ArrowRight className="w-3.5 h-3.5" />
                </button>
                <a
                  href={GAZETTE_URL}
                  target="_blank"
                  rel="noreferrer"
                  className="btn-outline-civic w-full py-2 px-4 text-xs inline-flex items-center justify-center gap-1.5"
                >
                  Inspect Official e-Gazette G.O. PDFs <ExternalLink className="w-3.5 h-3.5" />
                </a>
              </div>
            </div>

            <div className="gov-card p-5 space-y-3">
              <h3 className="text-xs font-bold uppercase tracking-wider text-civic-800">
                Other Telangana Secretariat Departments
              </h3>
              <div className="max-h-72 overflow-y-auto divide-y divide-borderwarm pr-1">
                {TELANGANA_DEPARTMENTS.filter((d) => d.slug !== activeDept.slug).map((d) => (
                  <button
                    key={d.slug}
                    type="button"
                    onClick={() => onSelectDepartment(d.slug)}
                    className="w-full text-left py-2 px-2 hover:bg-civic-50 rounded flex items-center justify-between gap-2 text-xs transition"
                  >
                    <span className="font-medium text-ink truncate">{d.name}</span>
                    <span className="font-mono text-[10px] font-bold text-civic-800 bg-civic-100 px-1.5 py-0.5 rounded shrink-0">
                      {d.code}
                    </span>
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // FULL 18-DEPARTMENT DIRECTORY VIEW
  const filtered = TELANGANA_DEPARTMENTS.filter((d) => {
    if (groupFilter === 'URBAN' && d.group !== 'Urban, Municipal & Land Administration') return false;
    if (groupFilter === 'ALLIED' && d.group !== 'NOC, Finance, Infrastructure & Allied Departments') return false;
    if (!query.trim()) return true;
    const q = query.toLowerCase();
    return (
      d.name.toLowerCase().includes(q) ||
      d.code.toLowerCase().includes(q) ||
      d.ministryPortfolio.toLowerCase().includes(q) ||
      d.roleInBuildingPermits.toLowerCase().includes(q)
    );
  });

  return (
    <div className="space-y-6">
      <div className="gov-card p-6 border-l-4 border-l-civic-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <p className="text-xs font-bold uppercase tracking-wider text-amber-700">
            Government of Telangana • Inter-Departmental Governance Network
          </p>
          <h1 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900 mt-1">
            State Departments, Urban Authorities &amp; NOC Wings ({TELANGANA_DEPARTMENTS.length})
          </h1>
          <p className="text-xs sm:text-sm text-muted mt-1">
            Click any department below to inspect its statutory mandate, role in building permission approvals, recent G.O. amendments, and official portal links.
          </p>
        </div>

        <div className="relative w-full md:w-72 shrink-0">
          <Search className="w-4 h-4 text-muted absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search Finance, Revenue, Fire, HMDA..."
            className="gov-input pl-9"
          />
        </div>
      </div>

      <div className="flex flex-wrap items-center gap-2">
        {[
          { id: 'ALL' as const, label: `All Departments (${TELANGANA_DEPARTMENTS.length})` },
          { id: 'URBAN' as const, label: 'Urban, Municipal & Land Administration (9)' },
          { id: 'ALLIED' as const, label: 'NOC, Finance, Taxes, Energy & Allied Wings (9)' },
        ].map((tab) => (
          <button
            key={tab.id}
            type="button"
            onClick={() => setGroupFilter(tab.id)}
            className={`px-4 py-1.5 rounded-full text-xs font-bold border transition ${
              groupFilter === tab.id
                ? 'bg-civic-800 text-white border-civic-800'
                : 'bg-white text-civic-900 border-borderwarm hover:bg-civic-50'
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4">
        {filtered.map((dept) => (
          <div
            key={dept.slug}
            className="gov-card p-5 flex flex-col justify-between space-y-4 hover:border-civic-800 hover:shadow-md transition"
          >
            <div className="space-y-2">
              <div className="flex items-center justify-between gap-2">
                <span className="font-mono text-xs font-bold px-2.5 py-0.5 rounded bg-civic-100 text-civic-900">
                  {dept.code}
                </span>
                <span className="text-[11px] font-mono text-muted">Helpline: {dept.helpline.split('/')[0]}</span>
              </div>
              <h2 className="font-serif text-lg font-bold text-civic-900 leading-snug">
                {dept.name}
              </h2>
              <p className="text-[11.5px] font-semibold text-amber-800">{dept.teluguName}</p>
              <p className="text-xs text-muted line-clamp-3 leading-relaxed">
                {dept.roleInBuildingPermits}
              </p>
            </div>

            <div className="pt-3 border-t border-borderwarm flex items-center justify-between gap-2">
              <button
                type="button"
                onClick={() => onSelectDepartment(dept.slug)}
                className="btn-civic flex-1 py-2 px-3 text-xs inline-flex items-center justify-center gap-1.5"
              >
                <Building2 className="w-3.5 h-3.5" />
                View Rules &amp; Amendments
                <ArrowRight className="w-3.5 h-3.5" />
              </button>
              <a
                href={dept.officialPortalUrl}
                target="_blank"
                rel="noreferrer"
                title="Open external Telangana government website"
                className="btn-outline-civic p-2 text-xs"
              >
                <ExternalLink className="w-3.5 h-3.5" />
              </a>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};
