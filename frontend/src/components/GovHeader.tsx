import React, { useState } from 'react';
import {
  Bot,
  Building2,
  ChevronDown,
  ExternalLink,
  FileCheck2,
  Globe,
  Map,
  Menu,
  Newspaper,
  Radio,
  Scale,
  UploadCloud,
  X,
} from 'lucide-react';
import { GOV_REFERENCE_RESOURCES, TELANGANA_DEPARTMENTS } from '../data/govDepartmentsData';

export type PortalRoute =
  | 'HOME'
  | 'ABOUT'
  | 'DEPARTMENTS'
  | 'DEPARTMENT_DETAIL'
  | 'SERVICES'
  | 'UPLOAD'
  | 'REPORT'
  | 'OFFICER'
  | 'NEWS'
  | 'MAP_TELANGANA'
  | 'MAP_LOCALITY'
  | 'CONTACTS';

interface GovHeaderProps {
  route: PortalRoute;
  onNavigate: (next: PortalRoute) => void;
  onOpenDepartment: (slug: string) => void;
  hasReport: boolean;
  onOpenChat: () => void;
  fontScale: number;
  onFontScaleChange: (scale: number) => void;
  lang: 'EN' | 'TE';
  onLangChange: (lang: 'EN' | 'TE') => void;
}

export const GovHeader: React.FC<GovHeaderProps> = ({
  route,
  onNavigate,
  onOpenDepartment,
  hasReport,
  onOpenChat,
  fontScale,
  onFontScaleChange,
  lang,
  onLangChange,
}) => {
  const [openMenu, setOpenMenu] = useState<'DEPT' | 'SERVICES' | 'SOURCES' | null>(null);
  const [mobileOpen, setMobileOpen] = useState(false);

  const urbanDepts = TELANGANA_DEPARTMENTS.filter((d) => d.group === 'Urban, Municipal & Land Administration');
  const alliedDepts = TELANGANA_DEPARTMENTS.filter((d) => d.group === 'NOC, Finance, Infrastructure & Allied Departments');

  const isServiceActive =
    route === 'SERVICES' ||
    route === 'UPLOAD' ||
    route === 'REPORT' ||
    route === 'OFFICER' ||
    route === 'MAP_TELANGANA' ||
    route === 'MAP_LOCALITY';
  const isDeptActive = route === 'DEPARTMENTS' || route === 'DEPARTMENT_DETAIL';

  return (
    <header className="sticky top-0 z-40 shadow-md">
      {/* Row 1: Thin Official Government of Telangana GIGW Utility Bar */}
      <div className="bg-civic-900 text-white border-b border-civic-700/80 text-[11px] sm:text-[11.5px]">
        <div className="max-w-7xl mx-auto px-3 sm:px-6 min-h-[34px] py-1 flex flex-wrap items-center justify-between gap-1.5 sm:gap-2">
          <div className="flex items-center gap-1.5 sm:gap-2 font-medium tracking-wide min-w-0">
            <span className="inline-block w-2 h-2 rounded-full bg-amber-400 shrink-0" />
            <span className="truncate">
              {lang === 'EN' ? (
                <>
                  <span className="sm:hidden">NIRMANSETU | Telangana Pre-Scrutiny</span>
                  <span className="hidden sm:inline">NIRMANSETU PROJECT DEMO | Telangana Building Plan Pre-Scrutiny</span>
                </>
              ) : (
                'నిర్మాణ సేతు | తెలంగాణ భవన ప్రణాళిక పరిశీలన'
              )}
            </span>
          </div>

          <div className="flex items-center gap-1.5 sm:gap-3.5 flex-wrap">
            <a
              href="#main-content"
              className="hidden md:inline text-[#D4E8DC] hover:text-amber-300 underline-offset-2 hover:underline focus:outline-none focus:ring-2 focus:ring-amber-400 rounded px-1"
            >
              Skip to Main Content
            </a>

            <span className="text-civic-600 hidden md:inline">|</span>

            {/* GIGW Font Size Controls */}
            <div className="inline-flex items-center bg-civic-800 border border-civic-600 rounded overflow-hidden" aria-label="Font size controls">
              <button
                type="button"
                onClick={() => onFontScaleChange(93)}
                className={`px-1.5 py-0.5 text-[10.5px] font-bold transition focus:outline-none focus:ring-1 focus:ring-amber-400 ${
                  fontScale < 100 ? 'bg-amber-600 text-white' : 'text-[#D4E8DC] hover:bg-civic-700'
                }`}
                title="Decrease text size"
              >
                A-
              </button>
              <button
                type="button"
                onClick={() => onFontScaleChange(100)}
                className={`px-1.5 py-0.5 text-[10.5px] font-bold border-x border-civic-600 transition focus:outline-none focus:ring-1 focus:ring-amber-400 ${
                  fontScale === 100 ? 'bg-amber-600 text-white' : 'text-[#D4E8DC] hover:bg-civic-700'
                }`}
                title="Default text size"
              >
                A
              </button>
              <button
                type="button"
                onClick={() => onFontScaleChange(108)}
                className={`px-1.5 py-0.5 text-[10.5px] font-bold transition focus:outline-none focus:ring-1 focus:ring-amber-400 ${
                  fontScale > 100 ? 'bg-amber-600 text-white' : 'text-[#D4E8DC] hover:bg-civic-700'
                }`}
                title="Increase text size"
              >
                A+
              </button>
            </div>

            {/* Language Selector */}
            <div className="inline-flex items-center gap-1 bg-civic-800 border border-civic-600 rounded px-2 py-0.5">
              <Globe className="w-3 h-3 text-amber-400" />
              <select
                aria-label="Select Language"
                value={lang}
                onChange={(e) => onLangChange(e.target.value as 'EN' | 'TE')}
                className="bg-transparent text-[11px] font-semibold text-white focus:outline-none cursor-pointer"
              >
                <option value="EN" className="text-ink">English</option>
                <option value="TE" className="text-ink">తెలుగు</option>
              </select>
            </div>

            <button
              type="button"
              onClick={onOpenChat}
              className="inline-flex items-center gap-1 text-[11px] font-semibold px-2.5 py-0.5 rounded bg-amber-600 hover:bg-amber-500 text-white shadow-sm focus:outline-none focus:ring-2 focus:ring-amber-300"
            >
              <Bot className="w-3.5 h-3.5" />
              AI Helpdesk
            </button>
          </div>
        </div>
      </div>

      {/* Row 2: Crisp White GIGW Main Brand & Navigation Bar */}
      <div
        className="bg-white border-b border-gray-200 relative"
        onMouseLeave={() => setOpenMenu(null)}
      >
        <div className="max-w-7xl mx-auto px-3 sm:px-6 min-h-[68px] sm:min-h-[82px] py-1.5 sm:py-2 flex items-center justify-between gap-2 sm:gap-4">
          {/* Official Telangana Emblem + NirmanSetu Civic Seal */}
          <button
            type="button"
            onClick={() => onNavigate('HOME')}
            className="flex items-center gap-2 sm:gap-3 text-left group focus:outline-none focus:ring-2 focus:ring-amber-500 rounded-lg p-1 min-w-0"
          >
            <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
              <img
                src="/gov/telangana_emblem.png"
                alt="Government of Telangana Emblem"
                className="w-10 h-10 sm:w-12 sm:h-12 md:w-14 md:h-14 object-contain"
              />
              <span className="h-8 sm:h-10 w-[1.5px] bg-amber-500/60 rounded-full hidden sm:inline-block" />
              <img
                src="/gov/nirmansetu_logo.svg"
                alt="NirmanSetu Official Seal"
                className="w-9 h-9 sm:w-11 sm:h-11 md:w-12 md:h-12 object-contain"
              />
            </div>
            <div className="min-w-0">
              <div className="flex flex-wrap items-baseline gap-x-1.5 sm:gap-x-2">
                <span className="font-serif text-lg sm:text-[22px] font-bold text-civic-900 tracking-tight">
                  NirmanSetu
                </span>
                <span className="text-xs sm:text-sm font-bold text-amber-700">| నిర్మాణ సేతు</span>
              </div>
              <p className="text-[10.5px] sm:text-[11.5px] font-bold text-civic-800 leading-tight line-clamp-2 sm:line-clamp-none">
                {lang === 'EN'
                  ? 'Telangana Building Plan Pre-Scrutiny & Urban Regulatory Portal'
                  : 'తెలంగాణ భవన నిర్మాణ ప్రీ-స్క్రూటినీ & పట్టణ నిబంధనల పోర్టల్'}
              </p>
              <p className="text-[10.5px] text-gray-500 font-medium hidden 2xl:block">
                Municipal Administration &amp; Urban Development • BuildNow &amp; TG-bPASS Digital Gateway
              </p>
            </div>
          </button>

          {/* Desktop Primary GIGW Navigation Menu */}
          <nav aria-label="Primary Government Navigation" className="hidden lg:flex items-center gap-0.5 xl:gap-1 whitespace-nowrap shrink-0">
            {/* 1. Home */}
            <button
              type="button"
              onMouseEnter={() => setOpenMenu(null)}
              onClick={() => onNavigate('HOME')}
              className={`relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md transition focus:outline-none focus:ring-2 focus:ring-amber-500 ${
                route === 'HOME'
                  ? 'text-amber-700 bg-amber-50/70'
                  : 'text-civic-900 hover:text-civic-700 hover:bg-civic-50/70'
              }`}
            >
              {lang === 'EN' ? 'Home' : 'హోమ్'}
              {route === 'HOME' && <span className="absolute inset-x-0 bottom-0 h-[3px] bg-amber-600 rounded-t" />}
            </button>

            {/* 2. About */}
            <button
              type="button"
              onMouseEnter={() => setOpenMenu(null)}
              onClick={() => onNavigate('ABOUT')}
              className={`relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md transition focus:outline-none focus:ring-2 focus:ring-amber-500 ${
                route === 'ABOUT'
                  ? 'text-amber-700 bg-amber-50/70'
                  : 'text-civic-900 hover:text-civic-700 hover:bg-civic-50/70'
              }`}
            >
              {lang === 'EN' ? 'About' : 'మా గురించి'}
              {route === 'ABOUT' && <span className="absolute inset-x-0 bottom-0 h-[3px] bg-amber-600 rounded-t" />}
            </button>

            {/* 3. Departments (18 Telangana Government Departments Mega-Menu) */}
            <div className="relative" onMouseEnter={() => setOpenMenu('DEPT')}>
              <button
                type="button"
                onClick={() => onNavigate('DEPARTMENTS')}
                aria-expanded={openMenu === 'DEPT'}
                className={`relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md inline-flex items-center gap-1 transition focus:outline-none focus:ring-2 focus:ring-amber-500 ${
                  isDeptActive
                    ? 'text-amber-700 bg-amber-50/70'
                    : 'text-civic-900 hover:text-civic-700 hover:bg-civic-50/70'
                }`}
              >
                {lang === 'EN' ? 'Departments' : 'శాఖలు'}
                <ChevronDown className="w-3.5 h-3.5" />
                {isDeptActive && <span className="absolute inset-x-0 bottom-0 h-[3px] bg-amber-600 rounded-t" />}
              </button>
            </div>

            {/* 4. Services (Pre-Submission Verification, News Feed, Upcoming GIS Maps) */}
            <div className="relative" onMouseEnter={() => setOpenMenu('SERVICES')}>
              <button
                type="button"
                onClick={() => onNavigate('SERVICES')}
                aria-expanded={openMenu === 'SERVICES'}
                className={`relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md inline-flex items-center gap-1 transition focus:outline-none focus:ring-2 focus:ring-amber-500 ${
                  isServiceActive
                    ? 'text-amber-700 bg-amber-50/70'
                    : 'text-civic-900 hover:text-civic-700 hover:bg-civic-50/70'
                }`}
              >
                {lang === 'EN' ? 'Services' : 'సేవలు'}
                <ChevronDown className="w-3.5 h-3.5" />
                {isServiceActive && <span className="absolute inset-x-0 bottom-0 h-[3px] bg-amber-600 rounded-t" />}
              </button>
            </div>

            {/* 5. Way2News-Style Daily Civic & Construction News Feed */}
            <button
              type="button"
              onMouseEnter={() => setOpenMenu(null)}
              onClick={() => onNavigate('NEWS')}
              className={`relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md inline-flex items-center gap-1.5 transition focus:outline-none focus:ring-2 focus:ring-amber-500 ${
                route === 'NEWS'
                  ? 'text-amber-700 bg-amber-50/70'
                  : 'text-civic-900 hover:text-civic-700 hover:bg-civic-50/70'
              }`}
            >
              <span className="w-2 h-2 rounded-full bg-emerald-600 animate-pulse" />
              {lang === 'EN' ? 'News Feed' : 'వార్తలు & G.O.లు'}
              {route === 'NEWS' && <span className="absolute inset-x-0 bottom-0 h-[3px] bg-amber-600 rounded-t" />}
            </button>

            {/* 6. Sources & Reference Links */}
            <div className="relative" onMouseEnter={() => setOpenMenu('SOURCES')}>
              <button
                type="button"
                onClick={() => setOpenMenu(openMenu === 'SOURCES' ? null : 'SOURCES')}
                aria-expanded={openMenu === 'SOURCES'}
                className="relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md inline-flex items-center gap-1 text-civic-900 hover:text-civic-700 hover:bg-civic-50/70 transition focus:outline-none focus:ring-2 focus:ring-amber-500"
              >
                {lang === 'EN' ? 'Reference Links' : 'మూలాలు'}
                <ChevronDown className="w-3.5 h-3.5" />
              </button>
            </div>

            {/* 7. Contacts */}
            <button
              type="button"
              onMouseEnter={() => setOpenMenu(null)}
              onClick={() => onNavigate('CONTACTS')}
              className={`relative px-3.5 py-2.5 text-[13.5px] font-bold rounded-t-md transition focus:outline-none focus:ring-2 focus:ring-amber-500 ${
                route === 'CONTACTS'
                  ? 'text-amber-700 bg-amber-50/70'
                  : 'text-civic-900 hover:text-civic-700 hover:bg-civic-50/70'
              }`}
            >
              {lang === 'EN' ? 'Contacts' : 'సంప్రదించండి'}
              {route === 'CONTACTS' && <span className="absolute inset-x-0 bottom-0 h-[3px] bg-amber-600 rounded-t" />}
            </button>
          </nav>

          {/* Mobile Hamburger Button */}
          <button
            type="button"
            onClick={() => setMobileOpen(!mobileOpen)}
            aria-label="Toggle navigation menu"
            className="lg:hidden p-2.5 rounded-lg border border-gray-300 text-civic-900 hover:bg-civic-50 focus:outline-none focus:ring-2 focus:ring-amber-500"
          >
            {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </button>
        </div>

        {/* MEGA-MENU 1: 18 TELANGANA GOVERNMENT DEPARTMENTS */}
        {openMenu === 'DEPT' && (
          <div
            onMouseEnter={() => setOpenMenu('DEPT')}
            onMouseLeave={() => setOpenMenu(null)}
            className="hidden lg:block absolute inset-x-0 top-full bg-white border-b-4 border-civic-800 shadow-2xl z-50"
          >
            <div className="max-w-7xl mx-auto px-6 py-5">
              <div className="flex items-center justify-between pb-3 mb-4 border-b border-gray-200">
                <div>
                  <p className="text-[11px] font-bold uppercase tracking-wider text-amber-700">
                    Government of Telangana Inter-Departmental Directory (18 Stakeholder Wings)
                  </p>
                  <h3 className="font-serif text-lg font-bold text-civic-900">
                    Select Any Department to View Mandate, Statutory G.O. Amendments &amp; NOC Rules
                  </h3>
                </div>
                <button
                  type="button"
                  onClick={() => {
                    setOpenMenu(null);
                    onNavigate('DEPARTMENTS');
                  }}
                  className="btn-civic px-4 py-2 text-xs"
                >
                  Open Full 18-Department Directory &rarr;
                </button>
              </div>

              <div className="grid grid-cols-12 gap-6">
                <div className="col-span-6">
                  <p className="text-xs font-bold uppercase tracking-wider text-civic-800 mb-2.5 flex items-center gap-1.5">
                    <Building2 className="w-3.5 h-3.5 text-amber-600" />
                    Urban, Municipal &amp; Land Administration (9)
                  </p>
                  <div className="grid grid-cols-1 gap-1">
                    {urbanDepts.map((d) => (
                      <button
                        key={d.slug}
                        type="button"
                        onClick={() => {
                          setOpenMenu(null);
                          onOpenDepartment(d.slug);
                        }}
                        className="text-left px-3 py-1.5 rounded-lg hover:bg-civic-50 flex items-center justify-between group transition"
                      >
                        <span className="text-xs font-semibold text-gray-800 group-hover:text-civic-900">
                          {d.name}
                        </span>
                        <span className="font-mono text-[10px] font-bold px-2 py-0.5 rounded bg-civic-100 text-civic-800 shrink-0 ml-2">
                          {d.code}
                        </span>
                      </button>
                    ))}
                  </div>
                </div>

                <div className="col-span-6 border-l border-gray-200 pl-6">
                  <p className="text-xs font-bold uppercase tracking-wider text-civic-800 mb-2.5 flex items-center gap-1.5">
                    <Scale className="w-3.5 h-3.5 text-amber-600" />
                    NOC, Finance, Taxes, Infrastructure &amp; Allied Wings (9)
                  </p>
                  <div className="grid grid-cols-1 gap-1">
                    {alliedDepts.map((d) => (
                      <button
                        key={d.slug}
                        type="button"
                        onClick={() => {
                          setOpenMenu(null);
                          onOpenDepartment(d.slug);
                        }}
                        className="text-left px-3 py-1.5 rounded-lg hover:bg-civic-50 flex items-center justify-between group transition"
                      >
                        <span className="text-xs font-semibold text-gray-800 group-hover:text-civic-900">
                          {d.name}
                        </span>
                        <span className="font-mono text-[10px] font-bold px-2 py-0.5 rounded bg-amber-50 text-amber-800 border border-amber-200 shrink-0 ml-2">
                          {d.code}
                        </span>
                      </button>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* MEGA-MENU 2: CITIZEN ONLINE SERVICES */}
        {openMenu === 'SERVICES' && (
          <div
            onMouseEnter={() => setOpenMenu('SERVICES')}
            onMouseLeave={() => setOpenMenu(null)}
            className="hidden lg:block absolute right-6 xl:right-12 top-full w-[620px] max-w-[92vw] bg-white border border-gray-200 border-b-4 border-b-civic-800 rounded-b-xl shadow-2xl z-50 p-5"
          >
            <div className="flex items-center justify-between pb-2.5 mb-3 border-b border-gray-200">
              <span className="text-xs font-bold uppercase tracking-wider text-civic-800">
                MA&amp;UD Citizen Digital Services
              </span>
              <button
                type="button"
                onClick={() => {
                  setOpenMenu(null);
                  onNavigate('SERVICES');
                }}
                className="text-xs font-bold text-amber-700 hover:underline"
              >
                View All Citizen Services &rarr;
              </button>
            </div>

            <div className="space-y-2.5">
              <button
                type="button"
                onClick={() => {
                  setOpenMenu(null);
                  onNavigate('UPLOAD');
                }}
                className="w-full text-left p-3 rounded-xl border border-gray-200 hover:border-civic-700 hover:bg-civic-50/70 flex items-start gap-3.5 transition"
              >
                <div className="w-10 h-10 rounded-lg bg-civic-800 text-white flex items-center justify-center shrink-0">
                  <UploadCloud className="w-5 h-5" />
                </div>
                <div className="flex-1">
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-bold text-civic-900">
                      1. Pre-Submission Building Plan &amp; Document Verification
                    </span>
                    <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-emerald-100 text-emerald-800">
                      CORE SERVICE
                    </span>
                  </div>
                  <p className="text-xs text-gray-600 mt-0.5">
                    Upload Sale Deed, Survey, Architectural Plan &amp; NOC PDFs for instant G.O.168 / G.O.95 compliance scrutiny, 2D setback map &amp; fee check.
                  </p>
                </div>
              </button>

              <button
                type="button"
                onClick={() => {
                  setOpenMenu(null);
                  onNavigate('NEWS');
                }}
                className="w-full text-left p-3 rounded-xl border border-gray-200 hover:border-civic-700 hover:bg-civic-50/70 flex items-start gap-3.5 transition"
              >
                <div className="w-10 h-10 rounded-lg bg-amber-600 text-white flex items-center justify-center shrink-0">
                  <Newspaper className="w-5 h-5" />
                </div>
                <div className="flex-1">
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-bold text-civic-900">
                      2. Daily Construction, G.O. &amp; Civic Rules News Feed
                    </span>
                    <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-amber-100 text-amber-800">
                      SHORT 60–100 WORDS
                    </span>
                  </div>
                  <p className="text-xs text-gray-600 mt-0.5">
                    Crisp card-by-card daily updates on new Telangana G.O.s, GHMC/HMDA/HYDRAA circulars, Fire NOCs &amp; TDR rules.
                  </p>
                </div>
              </button>

              <button
                type="button"
                onClick={() => {
                  setOpenMenu(null);
                  onNavigate('MAP_TELANGANA');
                }}
                className="w-full text-left p-3 rounded-xl border border-gray-200 hover:border-civic-700 hover:bg-civic-50/70 flex items-start gap-3.5 transition"
              >
                <div className="w-10 h-10 rounded-lg bg-civic-700 text-white flex items-center justify-center shrink-0">
                  <Map className="w-5 h-5" />
                </div>
                <div className="flex-1">
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-bold text-civic-900">
                      3. Telangana District &amp; CURE Municipality GIS Map
                    </span>
                    <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-sky-100 text-sky-900">
                      LIVE GIS
                    </span>
                  </div>
                  <p className="text-xs text-gray-600 mt-0.5">
                    District borders, zoom-aware GHMC / Cyberabad / Malkajgiri divisions &amp; notified lake FTL buffer polygons.
                  </p>
                </div>
              </button>

              <button
                type="button"
                onClick={() => {
                  setOpenMenu(null);
                  onNavigate('MAP_LOCALITY');
                }}
                className="w-full text-left p-3 rounded-xl border border-gray-200 hover:border-amber-600 hover:bg-amber-50/50 flex items-start gap-3.5 transition"
              >
                <div className="w-10 h-10 rounded-lg bg-sky-700 text-white flex items-center justify-center shrink-0">
                  <Globe className="w-5 h-5" />
                </div>
                <div className="flex-1">
                  <div className="flex items-center gap-2">
                    <span className="text-sm font-bold text-civic-900">
                      4. Local Site Constraint Map (Lakes, Highways &amp; Malls)
                    </span>
                    <span className="text-[10px] font-bold px-2 py-0.5 rounded bg-emerald-100 text-emerald-900">
                      LIVE GPS
                    </span>
                  </div>
                  <p className="text-xs text-gray-600 mt-0.5">
                    L.B. Nagar &amp; Hyderabad localities — click blue lakes, red highways, or amber malls for no-build rules.
                  </p>
                </div>
              </button>

              <div className="pt-2 border-t border-gray-200 flex items-center justify-between gap-2">
                <button
                  type="button"
                  onClick={() => {
                    setOpenMenu(null);
                    onNavigate('OFFICER');
                  }}
                  className="text-xs font-bold text-civic-800 hover:text-amber-700 inline-flex items-center gap-1.5"
                >
                  <Scale className="w-3.5 h-3.5" />
                  Town Planning Officer Escalation Desk
                </button>

                {hasReport && (
                  <button
                    type="button"
                    onClick={() => {
                      setOpenMenu(null);
                      onNavigate('REPORT');
                    }}
                    className="text-xs font-bold text-emerald-800 hover:underline inline-flex items-center gap-1"
                  >
                    <FileCheck2 className="w-3.5 h-3.5" />
                    Return to Active Compliance Audit &rarr;
                  </button>
                )}
              </div>
            </div>
          </div>
        )}

        {/* MEGA-MENU 3: STATUTORY SOURCES & REFERENCE LINKS */}
        {openMenu === 'SOURCES' && (
          <div
            onMouseEnter={() => setOpenMenu('SOURCES')}
            onMouseLeave={() => setOpenMenu(null)}
            className="hidden lg:block absolute right-4 xl:right-6 top-full w-[500px] max-w-[92vw] bg-white border border-gray-200 border-b-4 border-b-civic-800 rounded-b-xl shadow-2xl z-50 p-4"
          >
            <p className="text-xs font-bold uppercase tracking-wider text-civic-800 pb-2 mb-2.5 border-b border-gray-200">
              Official Telangana Statutory Sources &amp; Open Portals
            </p>
            <div className="space-y-1.5">
              {GOV_REFERENCE_RESOURCES.map((res) => (
                <a
                  key={res.title}
                  href={res.url}
                  target="_blank"
                  rel="noreferrer"
                  className="block p-2.5 rounded-lg hover:bg-civic-50 transition group"
                >
                  <div className="flex items-center justify-between gap-2">
                    <span className="text-xs font-bold text-civic-900 group-hover:text-amber-700">
                      {res.title}
                    </span>
                    <ExternalLink className="w-3.5 h-3.5 text-gray-400 group-hover:text-amber-700 shrink-0" />
                  </div>
                  <p className="text-[11px] text-gray-500 mt-0.5">{res.description}</p>
                </a>
              ))}
            </div>
          </div>
        )}

        {/* Mobile Drawer */}
        {mobileOpen && (
          <div className="lg:hidden bg-white border-t border-gray-200 px-3 sm:px-4 py-3.5 space-y-1.5 shadow-xl max-h-[75vh] overflow-y-auto">
            {[
              { id: 'HOME' as PortalRoute, label: 'Home' },
              { id: 'ABOUT' as PortalRoute, label: 'About MA&UD & NirmanSetu' },
              { id: 'DEPARTMENTS' as PortalRoute, label: 'Departments (18 Wings)' },
              { id: 'SERVICES' as PortalRoute, label: 'Citizen Online Services (4)' },
              { id: 'UPLOAD' as PortalRoute, label: '↳ 01. Pre-Submission Plan Verification' },
              { id: 'NEWS' as PortalRoute, label: '↳ 02. Daily Construction & G.O. News Feed' },
              { id: 'MAP_TELANGANA' as PortalRoute, label: '↳ 03. Telangana District & Municipality GIS Map' },
              { id: 'MAP_LOCALITY' as PortalRoute, label: '↳ 04. Local Site Constraints Map (GPS)' },
              { id: 'OFFICER' as PortalRoute, label: '↳ Town Planning Officer Desk' },
              { id: 'CONTACTS' as PortalRoute, label: 'Contacts & Helplines' },
            ].map((item) => (
              <button
                key={item.id}
                type="button"
                onClick={() => {
                  setMobileOpen(false);
                  onNavigate(item.id);
                }}
                className={`w-full text-left px-3.5 py-2.5 rounded-lg text-sm font-bold ${
                  route === item.id ? 'bg-civic-800 text-white' : 'text-civic-900 hover:bg-civic-50'
                }`}
              >
                {item.label}
              </button>
            ))}

            <div className="pt-2.5 mt-2 border-t border-gray-200 flex flex-wrap gap-2">
              {hasReport && (
                <button
                  type="button"
                  onClick={() => {
                    setMobileOpen(false);
                    onNavigate('REPORT');
                  }}
                  className="flex-1 min-w-[140px] px-3 py-2.5 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-900 text-xs font-bold inline-flex items-center justify-center gap-1.5"
                >
                  <FileCheck2 className="w-4 h-4" />
                  Active Report
                </button>
              )}
              <button
                type="button"
                onClick={() => {
                  setMobileOpen(false);
                  onOpenChat();
                }}
                className="flex-1 min-w-[140px] px-3 py-2.5 rounded-lg bg-amber-600 text-white text-xs font-bold inline-flex items-center justify-center gap-1.5"
              >
                <Bot className="w-4 h-4" />
                AI Helpdesk
              </button>
            </div>
          </div>
        )}
      </div>

      {/* Row 3: Smooth Auto-Scrolling Official Updates Marquee Bar */}
      <div className="bg-[#EBF2EC] border-b border-[#CBDACA] text-xs">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 py-1.5 flex items-center gap-3 overflow-hidden">
          <button
            type="button"
            onClick={() => onNavigate('NEWS')}
            className="shrink-0 inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded bg-civic-800 text-white text-[10.5px] font-bold uppercase tracking-wider hover:bg-civic-700 z-10"
          >
            <Radio className="w-3 h-3 text-amber-400 animate-pulse" />
            Live Updates
          </button>
          <div className="flex-1 overflow-hidden relative">
            <div className="gov-marquee-track text-[11.5px] font-medium text-civic-900 items-center gap-10">
              {[0, 1].map((dup) => (
                <div key={dup} className="flex items-center gap-8 whitespace-nowrap pr-8">
                  <button type="button" onClick={() => onNavigate('NEWS')} className="hover:text-amber-700 hover:underline">
                    <strong>G.O.Ms.No. 95 (MA&amp;UD):</strong> Mandatory 10%+ TDR slabs notified for high-rises above 10 floors across GHMC &amp; HMDA.
                  </button>
                  <span className="text-amber-600 font-bold">&bull;</span>
                  <button type="button" onClick={() => onNavigate('MAP_TELANGANA')} className="hover:text-amber-700 hover:underline">
                    <strong>NEW GIS SERVICE:</strong> Zoom-aware Telangana District, Cyberabad MC, Malkajgiri MC &amp; Lake FTL Buffer Maps now live!
                  </button>
                  <span className="text-amber-600 font-bold">&bull;</span>
                  <button type="button" onClick={() => onNavigate('NEWS')} className="hover:text-amber-700 hover:underline">
                    <strong>TGFD Memo 3455/MSB/2026:</strong> Provisional Fire NOC mandatory above 15m residential &amp; 18m commercial height.
                  </button>
                  <span className="text-amber-600 font-bold">&bull;</span>
                  <button type="button" onClick={() => onNavigate('MAP_LOCALITY')} className="hover:text-amber-700 hover:underline">
                    <strong>LOCAL CONSTRAINTS:</strong> Check L.B. Nagar, Gachibowli &amp; Madhapur water-body, highway &amp; mall rules before buying land.
                  </button>
                  <span className="text-amber-600 font-bold">&bull;</span>
                  <button type="button" onClick={() => onNavigate('NEWS')} className="hover:text-amber-700 hover:underline">
                    <strong>G.O.Ms.No. 99 (HYDRAA):</strong> Strict 30m FTL zero-construction buffer enforced for notified lakes &ge; 10 Ha.
                  </button>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </header>
  );
};
