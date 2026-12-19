import { GAZETTE_URL, LAB_URL } from '../siteConfig';
import React from 'react';
import { ExternalLink, MapPin, Phone, ShieldCheck } from 'lucide-react';
import type { PortalRoute } from './GovHeader';

interface GovFooterProps {
  onNavigate: (route: PortalRoute) => void;
  onOpenDepartment: (slug: string) => void;
  health: any;
}

export const GovFooter: React.FC<GovFooterProps> = ({ onNavigate, onOpenDepartment, health }) => {
  const todayStr = new Date().toLocaleDateString('en-IN', {
    day: '2-digit',
    month: 'short',
    year: 'numeric',
  });

  return (
    <footer className="bg-[#10231A] text-white border-t-4 border-amber-600 mt-14">
      {/* Horizontal Scrolling Government Boards & Allied Real Estate Authority Logos Ribbon */}
      <div className="bg-[#FAF8F1] border-b border-borderwarm py-3.5 overflow-hidden">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 mb-2 flex items-center justify-between">
          <p className="text-[10.5px] font-bold uppercase tracking-widest text-civic-800">
            Associated Telangana Government Boards, Urban Authorities &amp; Statutory Registries
          </p>
          <span className="text-[10px] text-muted hidden sm:inline">Hover to pause</span>
        </div>
        <div className="overflow-hidden">
          <div className="gov-logo-marquee-track items-center gap-4">
            {[0, 1].map((dup) => (
              <div key={dup} className="flex items-center gap-4 pr-4">
                {[
                  { code: 'MA&UD', name: 'Municipal Admin & Urban Dev.', slug: 'maud', accent: 'bg-civic-800' },
                  { code: 'GHMC', name: 'Greater Hyderabad Corp.', slug: 'ghmc-cure', accent: 'bg-emerald-700' },
                  { code: 'CMC', name: 'Cyberabad Municipal Corp.', slug: 'ghmc-cure', accent: 'bg-blue-700' },
                  { code: 'MMC', name: 'Malkajgiri Municipal Corp.', slug: 'ghmc-cure', accent: 'bg-amber-600' },
                  { code: 'HMDA', name: 'Metro Dev. Authority', slug: 'hmda', accent: 'bg-purple-700' },
                  { code: 'DTCP', name: 'Town & Country Planning', slug: 'dtcp', accent: 'bg-teal-700' },
                  { code: 'HYDRAA', name: 'Lake & Asset Protection', slug: 'hydraa', accent: 'bg-sky-700' },
                  { code: 'TG-RERA', name: 'Real Estate Authority', slug: 'rera', accent: 'bg-rose-700' },
                  { code: 'IGRS', name: 'Registration & Stamps', slug: 'igrs', accent: 'bg-amber-700' },
                  { code: 'BHU BHARATI', name: 'Revenue Land Records', slug: 'revenue', accent: 'bg-green-800' },
                  { code: 'TGFD', name: 'Fire & Disaster Response', slug: 'fire', accent: 'bg-red-700' },
                  { code: 'TGPCB', name: 'Pollution Control Board', slug: 'environment', accent: 'bg-lime-800' },
                  { code: 'TGREDCO', name: 'Renewable Energy & Solar', slug: 'energy', accent: 'bg-cyan-700' },
                  { code: 'BUILDNOW', name: 'Unified Building Permits', slug: 'maud', accent: 'bg-civic-900' },
                ].map((board) => (
                  <button
                    key={`${dup}-${board.code}`}
                    type="button"
                    onClick={() => onOpenDepartment(board.slug)}
                    className="shrink-0 bg-white border border-borderwarm hover:border-civic-800 rounded-xl px-3.5 py-2 flex items-center gap-2.5 shadow-sm transition group"
                  >
                    <span className={`px-2 py-1 rounded-md text-[10px] font-mono font-bold text-white ${board.accent}`}>
                      {board.code}
                    </span>
                    <span className="text-[11px] font-bold text-civic-900 group-hover:text-amber-700 whitespace-nowrap">
                      {board.name}
                    </span>
                  </button>
                ))}
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Main 4-Column Telangana State Portal Footer Grid */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 py-11 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
        {/* Column 1 — Directory Links */}
        <div>
          <h3 className="text-sm font-bold uppercase tracking-wider text-amber-400 border-b border-civic-700 pb-2 mb-4">
            Directory &amp; Allied Portals
          </h3>
          <ul className="space-y-2.5 text-xs text-[#D6E6DC]">
            <li>
              <a
                href="https://tgbpass.telangana.gov.in/"
                target="_blank"
                rel="noreferrer"
                className="hover:text-amber-300 inline-flex items-center gap-1.5 focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> BuildNow / TG-bPASS Single Window
                <ExternalLink className="w-3 h-3 opacity-70" />
              </a>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onOpenDepartment('revenue')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Bhu Bharati Land Records Portal
              </button>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onOpenDepartment('igrs')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Registration &amp; Stamps (IGRS Telangana)
              </button>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onOpenDepartment('rera')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> TG-RERA Registered Projects
              </button>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onOpenDepartment('hmda')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> HMDA &amp; DTCP Master Plans
              </button>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onNavigate('DEPARTMENTS')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> 18-Department Secretariat Directory
              </button>
            </li>
          </ul>
        </div>

        {/* Column 2 — Sources & Statutory Records */}
        <div>
          <h3 className="text-sm font-bold uppercase tracking-wider text-amber-400 border-b border-civic-700 pb-2 mb-4">
            Sources &amp; Statutory Records
          </h3>
          <ul className="space-y-2.5 text-xs text-[#D6E6DC]">
            <li>
              <a
                href={GAZETTE_URL}
                target="_blank"
                rel="noreferrer"
                className="hover:text-amber-300 inline-flex items-center gap-1.5 focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Telangana e-Gazette Demo
                <ExternalLink className="w-3 h-3 opacity-70" />
              </a>
            </li>
            <li>
              <a href={LAB_URL} className="hover:text-amber-300">Regulatory Lab</a>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onOpenDepartment('survey')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Cadastral, TSLR &amp; Village Maps
              </button>
            </li>
            <li>
              <a
                href="https://registration.telangana.gov.in/"
                target="_blank"
                rel="noreferrer"
                className="hover:text-amber-300 inline-flex items-center gap-1.5 focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Market Value &amp; Stamp Duty Rates
              </a>
            </li>
            <li>
              <a
                href="https://registration.telangana.gov.in/"
                target="_blank"
                rel="noreferrer"
                className="hover:text-amber-300 inline-flex items-center gap-1.5 focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Prohibited Properties List (Section 22-A)
              </a>
            </li>
            <li>
              <button
                type="button"
                onClick={() => onOpenDepartment('hydraa')}
                className="hover:text-amber-300 inline-flex items-center gap-1.5 text-left focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> HYDRAA Notified Lakes &amp; FTL Directory
              </button>
            </li>
            <li>
              <a
                href="https://data.telangana.gov.in/"
                target="_blank"
                rel="noreferrer"
                className="hover:text-amber-300 inline-flex items-center gap-1.5 focus:outline-none focus:ring-1 focus:ring-amber-400 rounded"
              >
                <span>&rsaquo;</span> Open Data Telangana Portal
              </a>
            </li>
          </ul>
        </div>

        {/* Column 3 — Official Helplines & Citizen Contacts */}
        <div>
          <h3 className="text-sm font-bold uppercase tracking-wider text-amber-400 border-b border-civic-700 pb-2 mb-4">
            Helplines &amp; Citizen Desk
          </h3>
          <ul className="space-y-2.5 text-xs text-[#D6E6DC]">
            <li className="flex items-start gap-2">
              <Phone className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>
                <strong className="text-white">MA&amp;UD / BuildNow Helpdesk:</strong> 1800-599-2266
              </span>
            </li>
            <li className="flex items-start gap-2">
              <Phone className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>
                <strong className="text-white">Land Records &amp; IGRS Center:</strong> 1800-599-4788
              </span>
            </li>
            <li className="flex items-start gap-2">
              <Phone className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>
                <strong className="text-white">GHMC &amp; CURE Control Room:</strong> 040-21111111
              </span>
            </li>
            <li className="flex items-start gap-2">
              <Phone className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>
                <strong className="text-white">TG-RERA Grievance Cell:</strong> 040-29394972
              </span>
            </li>
            <li className="flex items-start gap-2">
              <Phone className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>
                <strong className="text-white">Fire &amp; Disaster Control:</strong> 101 / 040-23442944
              </span>
            </li>
            <li className="flex items-start gap-2">
              <Phone className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>
                <strong className="text-white">Anti-Corruption Bureau (ACB):</strong> 1064
              </span>
            </li>
          </ul>
        </div>

        {/* Column 4 — Official Social Channels & Nodal Secretariat */}
        <div className="space-y-4">
          <h3 className="text-sm font-bold uppercase tracking-wider text-amber-400 border-b border-civic-700 pb-2">
            Official Channels &amp; Secretariat
          </h3>

          <div className="flex items-center gap-2.5">
            {[
              { label: 'Facebook', char: 'f', url: 'https://www.telangana.gov.in/' },
              { label: 'X (Twitter)', char: '𝕏', url: 'https://www.telangana.gov.in/' },
              { label: 'YouTube', char: '▶', url: 'https://www.telangana.gov.in/' },
              { label: 'Instagram', char: '◎', url: 'https://www.telangana.gov.in/' },
              { label: 'WhatsApp', char: 'W', url: 'https://www.telangana.gov.in/' },
            ].map((soc) => (
              <a
                key={soc.label}
                href={soc.url}
                target="_blank"
                rel="noreferrer"
                aria-label={soc.label}
                title={soc.label}
                className="w-8 h-8 rounded-full bg-civic-800 hover:bg-amber-600 border border-civic-600 text-white text-xs font-bold flex items-center justify-center transition focus:outline-none focus:ring-2 focus:ring-amber-400"
              >
                {soc.char}
              </a>
            ))}
          </div>

          <div className="bg-civic-900/90 border border-civic-700 rounded-xl p-3.5 space-y-2 text-xs text-[#D6E6DC]">
            <div className="flex items-center gap-2">
              <img src="/gov/telangana_emblem.png" alt="Telangana Emblem" className="w-8 h-8 object-contain" />
              <div>
                <p className="font-bold text-white text-[11.5px]">Nodal Administrative Office</p>
                <p className="text-[10.5px] text-amber-300">MA&amp;UD Department, Govt. of Telangana</p>
              </div>
            </div>
            <p className="text-[11px] leading-relaxed flex items-start gap-1.5">
              <MapPin className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>Dr. B.R. Ambedkar Telangana State Secretariat, Tank Bund, Hyderabad – 500022</span>
            </p>
            <div className="pt-1.5 border-t border-civic-700/70 flex items-center justify-between text-[10.5px] font-mono">
              <span className="inline-flex items-center gap-1 text-emerald-300">
                <ShieldCheck className="w-3.5 h-3.5" />
                {health ? 'DCR Engine Online' : 'Syncing...'}
              </span>
              <span>{health ? `${health.rag_chunks_indexed} Statutory Chunks` : 'G.O.95/2026'}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Bottom GIGW Compliance, Legal Policies & W3C/NIC Badges Strip */}
      <div className="border-t border-civic-800 bg-[#0B1912] py-5">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 space-y-4">
          {/* Pipe-Separated Utility Links */}
          <div className="flex flex-wrap items-center justify-center gap-x-2.5 gap-y-1.5 text-[11.5px] text-[#C2D8CA]">
            {[
              { label: 'Site Map', action: () => onNavigate('SERVICES') },
              { label: 'Screen Reader', action: () => onNavigate('ABOUT') },
              { label: 'Contact Us', action: () => onNavigate('CONTACTS') },
              { label: 'Terms Of Use', action: () => onNavigate('ABOUT') },
              { label: 'Disclaimer', action: () => onNavigate('ABOUT') },
              { label: 'Accessibility Statement', action: () => onNavigate('ABOUT') },
              { label: 'Website Policies', action: () => onNavigate('ABOUT') },
              { label: 'Cyber Security', action: () => onNavigate('ABOUT') },
              { label: 'Help & FAQs', action: () => onNavigate('CONTACTS') },
              { label: 'Citizen Grievance', action: () => onNavigate('CONTACTS') },
            ].map((lnk, i, arr) => (
              <React.Fragment key={lnk.label}>
                <button
                  type="button"
                  onClick={lnk.action}
                  className="hover:text-amber-300 hover:underline focus:outline-none focus:ring-1 focus:ring-amber-400 rounded px-1"
                >
                  {lnk.label}
                </button>
                {i < arr.length - 1 && <span className="text-civic-600">|</span>}
              </React.Fragment>
            ))}
          </div>

          {/* Copyright & Ownership Notice */}
          <p className="text-center text-[11.5px] text-[#9FBBA9]">
            Copyright &copy; 2026 <strong className="text-white">Government of Telangana</strong>. Content owned, maintained and updated by{' '}
            <strong className="text-white">Municipal Administration &amp; Urban Development (MA&amp;UD)</strong> &amp; Allied Urban Planning Departments.
            Last updated on: <span className="text-amber-300 font-semibold">{todayStr}</span>.
          </p>

          {/* Compliance Badges Row */}
          <div className="flex flex-wrap items-center justify-center gap-2.5 pt-1">
            {[
              'W3C WCAG 2.1 AA',
              'W3C HTML5 Valid',
              'W3C CSS3',
              'NIC / GIGW 3.0 Standard',
              'Digital Telangana',
            ].map((badge) => (
              <span
                key={badge}
                className="px-2.5 py-1 rounded border border-civic-700 bg-civic-900/90 text-[10.5px] font-mono font-semibold text-[#D6E6DC]"
              >
                {badge}
              </span>
            ))}
          </div>
        </div>
      </div>
    </footer>
  );
};
