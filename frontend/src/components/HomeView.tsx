import React, { useEffect, useState } from 'react';
import {
  ArrowRight,
  Building2,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  ExternalLink,
  FileCheck2,
  FileText,
  FileUp,
  Landmark,
  Map,
  Newspaper,
  Scale,
  ShieldCheck,
  Users,
} from 'lucide-react';
import { fetchGovNews, type GovNewsItem } from '../api';
import { TELANGANA_DEPARTMENTS } from '../data/govDepartmentsData';
import type { PortalRoute } from './GovHeader';

interface HomeViewProps {
  onNavigate: (route: PortalRoute) => void;
  onOpenDepartment: (slug: string) => void;
  onOpenChat: () => void;
  lang: 'EN' | 'TE';
}

export const HomeView: React.FC<HomeViewProps> = ({
  onNavigate,
  onOpenDepartment,
  onOpenChat,
  lang,
}) => {
  const [newsItems, setNewsItems] = useState<GovNewsItem[]>([]);
  const [newsIdx, setNewsIdx] = useState(0);

  useEffect(() => {
    fetchGovNews('ALL')
      .then((res) => setNewsItems(res.items || []))
      .catch(() => null);
  }, []);

  const activeNews = newsItems[newsIdx] || null;

  return (
    <div className="space-y-10">
      {/* SECTION 1: OFFICIAL GOVERNMENT HERO BANNER + STATE LEADERSHIP DIGNITARY CARDS */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-stretch">
        {/* Left 8 Columns: Official Telangana Building Pre-Scrutiny Hero */}
        <div className="lg:col-span-8 rounded-2xl overflow-hidden border border-borderwarm shadow-md bg-civic-900 text-white relative flex flex-col justify-between">
          <img
            src="/gov/hyderabad_urban_corridor.jpg"
            alt="Hyderabad Metropolitan Urban Growth Corridor"
            className="absolute inset-0 w-full h-full object-cover opacity-25"
          />
          <div className="absolute inset-0 bg-gradient-to-r from-[#0F241A]/95 via-[#14261E]/90 to-[#1F3A2D]/75" />

          <div className="relative p-6 sm:p-8 space-y-4">
            <div className="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/50 text-amber-300 text-xs font-bold tracking-wide">
              <ShieldCheck className="w-3.5 h-3.5" />
              {lang === 'EN'
                ? 'OFFICIAL CITIZEN PRE-SCRUTINY PORTAL • MA&UD, GOVT. OF TELANGANA'
                : 'అధికారిక భవన నిర్మాణ ప్రీ-స్క్రూటినీ పోర్టల్ • తెలంగాణ ప్రభుత్వము'}
            </div>

            <h1 className="font-serif text-3xl sm:text-4xl font-bold leading-tight text-white">
              {lang === 'EN'
                ? 'Single-Pass Building Plan Verification & Statutory Compliance Gateway'
                : 'ఏకీకృత భవన నిర్మాణ ప్లాన్ పరిశీలన & ప్రభుత్వ నిబంధనల పోర్టల్'}
            </h1>

            <p className="text-sm sm:text-[15px] text-[#D8EAE0] leading-relaxed max-w-2xl">
              Verify your residential, commercial, or high-rise building proposal against consolidated{' '}
              <strong className="text-white">Telangana Building Rules (G.O.Ms.No. 168 to G.O.Ms.No. 95)</strong>,{' '}
              <strong className="text-white">TGFD Fire NOC Circulars</strong>,{' '}
              <strong className="text-white">HYDRAA Lake FTL Buffers</strong>, and{' '}
              <strong className="text-white">Master Plan Road Widening</strong> norms prior to official filing—eliminating
              repeated municipal rejections.
            </p>

            <div className="flex flex-wrap items-center gap-3 pt-2">
              <button
                type="button"
                onClick={() => onNavigate('UPLOAD')}
                className="px-5 py-3 rounded-xl bg-amber-600 hover:bg-amber-500 text-white text-sm font-bold inline-flex items-center gap-2 shadow-lg focus:outline-none focus:ring-2 focus:ring-amber-300 transition"
              >
                <FileUp className="w-4 h-4" />
                Verify Building Plan Documents
                <ArrowRight className="w-4 h-4" />
              </button>

              <button
                type="button"
                onClick={() => onNavigate('NEWS')}
                className="px-4 py-3 rounded-xl bg-white/10 hover:bg-white/20 border border-white/30 text-white text-sm font-bold inline-flex items-center gap-2 backdrop-blur-sm transition"
              >
                <Newspaper className="w-4 h-4 text-amber-300" />
                Daily Construction &amp; G.O. News
              </button>

              <button
                type="button"
                onClick={() => onNavigate('DEPARTMENTS')}
                className="px-4 py-3 rounded-xl bg-white/10 hover:bg-white/20 border border-white/25 text-white text-sm font-semibold inline-flex items-center gap-2 transition"
              >
                <Landmark className="w-4 h-4 text-emerald-300" />
                18 Departments
              </button>
            </div>
          </div>

          {/* Bottom Governance Metrics Strip */}
          <div className="relative bg-[#0B1B13]/90 border-t border-civic-700/80 px-6 py-3.5 grid grid-cols-2 sm:grid-cols-4 gap-4">
            {[
              { k: 'GHMC • CMC • MMC', v: '3 CURE Corporations + HMDA' },
              { k: '21 Days SLA', v: 'Statutory Single-Window Mandate' },
              { k: 'G.O.Ms.No. 95', v: 'Latest DCR & TDR Rules Active' },
              { k: '18 Departments', v: 'Integrated NOC & Rule Directory' },
            ].map((m) => (
              <div key={m.k}>
                <p className="text-xs sm:text-sm font-bold text-amber-400">{m.k}</p>
                <p className="text-[11px] text-[#C5DBD0] mt-0.5">{m.v}</p>
              </div>
            ))}
          </div>
        </div>

        {/* Right 4 Columns: Official Government of Telangana State Leadership Dignitaries */}
        <div className="lg:col-span-4 flex flex-col justify-between gap-3.5">
          <div className="gov-card p-4 border-t-4 border-t-civic-800 flex-1 flex flex-col justify-center">
            <div className="flex items-center gap-3.5">
              <img
                src="/gov/cm_revanth_reddy.png"
                alt="Sri A. Revanth Reddy, Hon'ble Chief Minister of Telangana"
                className="w-20 h-24 rounded-xl object-cover object-top border-2 border-amber-500 shadow-sm shrink-0 bg-civic-50"
              />
              <div className="space-y-1">
                <span className="inline-block text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-civic-100 text-civic-900 border border-[#C5DEC9]">
                  Hon&apos;ble Chief Minister
                </span>
                <h2 className="font-serif text-lg font-bold text-civic-900 leading-snug">
                  Sri A. Revanth Reddy
                </h2>
                <p className="text-xs font-semibold text-amber-800 leading-snug">
                  Hon&apos;ble Chief Minister &amp; Minister for MA&amp;UD
                </p>
                <p className="text-[11px] text-muted">Government of Telangana</p>
              </div>
            </div>
          </div>

          <div className="gov-card p-4 border-t-4 border-t-amber-600 flex-1 flex flex-col justify-center">
            <div className="flex items-center gap-3.5">
              <img
                src="/gov/dycm_bhatti_vikramarka.png"
                alt="Sri Mallu Bhatti Vikramarka, Hon'ble Deputy Chief Minister of Telangana"
                className="w-20 h-24 rounded-xl object-cover object-top border-2 border-civic-700 shadow-sm shrink-0 bg-civic-50"
              />
              <div className="space-y-1">
                <span className="inline-block text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded bg-amber-50 text-amber-900 border border-amber-200">
                  Hon&apos;ble Deputy Chief Minister
                </span>
                <h2 className="font-serif text-lg font-bold text-civic-900 leading-snug">
                  Sri Mallu Bhatti Vikramarka
                </h2>
                <p className="text-xs font-semibold text-civic-800 leading-snug">
                  Minister for Finance, Planning &amp; Energy
                </p>
                <p className="text-[11px] text-muted">Government of Telangana</p>
              </div>
            </div>
          </div>

          {/* Official State Emblem & Quick AI Citizen Helpdesk Strip */}
          <div className="bg-civic-800 text-white rounded-xl px-4 py-3 flex items-center justify-between gap-3 shadow-sm">
            <div className="flex items-center gap-2.5">
              <img src="/gov/telangana_emblem.png" alt="Telangana State Emblem" className="w-9 h-9 object-contain" />
              <div>
                <p className="text-xs font-bold text-white">24&times;7 Statutory Rule Helpdesk</p>
                <p className="text-[10.5px] text-[#C8E2D2]">Ask G.O.168 / G.O.95 queries with citations</p>
              </div>
            </div>
            <button
              type="button"
              onClick={onOpenChat}
              className="px-3 py-1.5 rounded-lg bg-amber-600 hover:bg-amber-500 text-xs font-bold text-white shrink-0 transition"
            >
              Ask AI &rarr;
            </button>
          </div>
        </div>
      </section>

      {/* SECTION 2: ONLINE CITIZEN SERVICES HUB (3 SERVICES) */}
      <section className="space-y-4">
        <div className="flex flex-wrap items-end justify-between gap-3 border-b border-borderwarm pb-2.5">
          <div>
            <p className="text-[11px] font-bold uppercase tracking-widest text-amber-700">
              Online Citizen e-Services • Municipal Administration &amp; Urban Development
            </p>
            <h2 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900">
              Digital Urban Planning &amp; Pre-Submission Services
            </h2>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('SERVICES')}
            className="text-xs font-bold text-civic-800 hover:text-amber-700 inline-flex items-center gap-1"
          >
            View Complete Citizen Services Charter <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
          {/* Service 1: Pre-Submission Building Plan Verification */}
          <div className="gov-card p-6 border-t-4 border-t-civic-800 flex flex-col justify-between space-y-4 hover:shadow-md transition">
            <div className="space-y-3">
              <div className="flex items-center justify-between">
                <div className="w-11 h-11 rounded-xl bg-civic-800 text-white flex items-center justify-center">
                  <FileCheck2 className="w-5 h-5" />
                </div>
                <span className="text-[10.5px] font-bold uppercase px-2.5 py-0.5 rounded-full bg-emerald-100 text-emerald-900 border border-emerald-300">
                  Online Service • Active
                </span>
              </div>
              <h3 className="font-serif text-xl font-bold text-civic-900">
                Pre-Submission Building Plan &amp; Document Scrutiny
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                Upload your Registered Sale Deed, Survey &amp; Master Plan Extract, Architectural Area/Setback Schedule,
                Structural Certificate, and NOCs. Receive an instant clause-cited compliance dossier, 2D setback diagram,
                and statutory fee &amp; TDR calculation.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('UPLOAD')}
              className="btn-civic w-full py-2.5 px-4 text-xs inline-flex items-center justify-center gap-2"
            >
              Upload Documents &amp; Verify Plan <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          {/* Service 2: Way2News-Style Short Construction & Government News Feed */}
          <div className="gov-card p-6 border-t-4 border-t-amber-600 flex flex-col justify-between space-y-4 hover:shadow-md transition">
            <div className="space-y-3">
              <div className="flex items-center justify-between">
                <div className="w-11 h-11 rounded-xl bg-amber-600 text-white flex items-center justify-center">
                  <Newspaper className="w-5 h-5" />
                </div>
                <span className="text-[10.5px] font-bold uppercase px-2.5 py-0.5 rounded-full bg-amber-100 text-amber-900 border border-amber-300">
                  60–100 Word Daily Cards
                </span>
              </div>
              <h3 className="font-serif text-xl font-bold text-civic-900">
                Daily Construction, G.O. &amp; Civic Rules News Feed
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                Stay updated in 25 seconds per story. Browse short, crisp 60–100 word daily news digests on new MA&amp;UD
                Government Orders, GHMC/HMDA/HYDRAA circulars, Fire &amp; Aviation NOC norms, TDR slabs, and RERA updates.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('NEWS')}
              className="w-full py-2.5 px-4 rounded-lg bg-amber-600 hover:bg-amber-700 text-white font-bold text-xs inline-flex items-center justify-center gap-2 transition"
            >
              Open Daily Short News Feed <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          {/* Service 3: Upcoming GIS Maps Module */}
          <div className="gov-card-warm p-6 border-t-4 border-t-civic-600 flex flex-col justify-between space-y-4">
            <div className="space-y-3">
              <div className="flex items-center justify-between">
                <div className="w-11 h-11 rounded-xl bg-civic-700 text-white flex items-center justify-center">
                  <Map className="w-5 h-5" />
                </div>
                <span className="text-[10.5px] font-bold uppercase px-2.5 py-0.5 rounded-full bg-civic-100 text-civic-800 border border-[#B7D4C3]">
                  Upcoming GIS Service
                </span>
              </div>
              <h3 className="font-serif text-xl font-bold text-civic-900">
                GIS Master Plan, Cadastral &amp; Buffer Map Explorer
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                Interactive geospatial parcel lookup integrating HMDA/GHMC Master Plan land-use zones, proposed road-widening
                alignments, HYDRAA notified lake FTL buffers, and AAI Colour-Coded elevation grids.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('SERVICES')}
              className="btn-outline-civic w-full py-2.5 px-4 text-xs inline-flex items-center justify-center gap-2"
            >
              View GIS Service Specification <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      </section>

      {/* SECTION 3: WHO APPROVES YOUR BUILDING PLAN? — SANCTIONING AUTHORITY & MUNICIPAL HIERARCHY */}
      <section className="gov-card p-6 sm:p-7 space-y-5">
        <div className="flex flex-wrap items-end justify-between gap-3 border-b border-borderwarm pb-3">
          <div>
            <p className="text-[11px] font-bold uppercase tracking-widest text-civic-700">
              Telangana Municipalities Act, 2019 • GHMC Act, 1955 • BuildNow Single-Window Regime
            </p>
            <h2 className="font-serif text-2xl font-bold text-civic-900">
              Who Sanctions Your Building Plan? — Approval Authorities &amp; Thresholds
            </h2>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('OFFICER')}
            className="btn-outline-civic px-3.5 py-2 text-xs inline-flex items-center gap-1.5"
          >
            <Scale className="w-3.5 h-3.5 text-civic-800" />
            Town Planning Officer Escalation Desk
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
          {[
            {
              tier: 'Category A • Instant Registration',
              threshold: 'Plot ≤ 200 sq.m & Height ≤ 10m (G+2)',
              authority: 'Automated BuildNow Digital Registry (ULB / Corporation)',
              sla: 'Instant Online Certificate',
              details:
                'Plots up to 75 sq.yd pay ₹1 token fee; plots 75 sq.yd – 200 sq.m receive instant registration upon deed & setback declaration upload without pre-inspection.',
            },
            {
              tier: 'Category B • Self-Certification',
              threshold: 'Plot 200 – 500 sq.m & Height ≤ 10m (Residential)',
              authority: 'Zonal Assistant City Planner (ACP) — GHMC / CMC / MMC / ULB',
              sla: 'Instant Permit (15-Day Post-Audit)',
              details:
                'Licensed Architect & Owner jointly self-certify G.O.168 setbacks; 10% BUA mortgage applies where mandated; municipal town planning verifies on-site plinth.',
            },
            {
              tier: 'Category C • Single-Window Scrutiny',
              threshold: 'Plot > 500 sq.m or Height 10m – 15m (Non-MSB)',
              authority: 'Municipal Commissioner / Chief City Planner or HMDA / DTCP',
              sla: '21-Day Statutory Single Window',
              details:
                'Technical scrutiny of Master Plan land use, road-widening surrender, parking area %, RWH, Cool Roof SRI ≥ 78, Rooftop Solar & EV bays before fee challan.',
            },
            {
              tier: 'Category D • High-Rise / MSB Committee',
              threshold: 'Height > 15m (Residential) or > 18m (Commercial)',
              authority: 'MSB Technical Committee (GHMC / HMDA) + TGFD & AAI',
              sla: '21–30 Days Multi-Agency NOC Window',
              details:
                'Requires Provisional Fire NOC (Memo 3455/MSB/2026), AAI CCZM NOC, Structural Peer Review, Soil Test, and Mandatory 10%+ TDR above 10 floors (G.O.95).',
            },
          ].map((cat) => (
            <div key={cat.tier} className="rounded-xl border border-borderwarm bg-[#FAF9F4] p-4 flex flex-col justify-between space-y-3">
              <div className="space-y-2">
                <span className="inline-block text-[10.5px] font-bold uppercase tracking-wider px-2.5 py-0.5 rounded bg-civic-800 text-white">
                  {cat.tier}
                </span>
                <p className="text-xs font-mono font-bold text-amber-800">{cat.threshold}</p>
                <p className="text-sm font-bold text-civic-900 leading-snug">{cat.authority}</p>
                <p className="text-xs text-muted leading-relaxed">{cat.details}</p>
              </div>
              <div className="pt-2 border-t border-borderwarm flex items-center justify-between text-[11px] font-semibold text-civic-800">
                <span className="inline-flex items-center gap-1">
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700" />
                  SLA: {cat.sla}
                </span>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* SECTION 4: SPLIT PANEL — LIVE SHORT NEWS CARD PREVIEW + OFFICIAL CIRCULARS & GAZETTE BOARD */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
        {/* Left 6 Cols: Way2News-Style Crisp 60-100 Word News Reader Preview */}
        <div className="lg:col-span-6 gov-card overflow-hidden flex flex-col justify-between">
          <div>
            <div className="px-5 py-3.5 bg-civic-800 text-white flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Newspaper className="w-4 h-4 text-amber-400" />
                <span className="text-xs font-bold uppercase tracking-wider">
                  Daily Construction &amp; G.O. Short News (60–100 Words)
                </span>
              </div>
              <button
                type="button"
                onClick={() => onNavigate('NEWS')}
                className="text-[11px] font-bold text-amber-300 hover:underline"
              >
                Full Reader &rarr;
              </button>
            </div>

            {activeNews ? (
              <div className="p-5 space-y-3">
                <div className="relative h-44 rounded-xl overflow-hidden border border-borderwarm">
                  <img
                    src={activeNews.image_url}
                    alt={activeNews.headline}
                    className="w-full h-full object-cover"
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-black/20 to-transparent" />
                  <div className="absolute top-2.5 left-2.5 flex items-center gap-1.5">
                    <span className="px-2.5 py-0.5 rounded bg-amber-600 text-white text-[10.5px] font-bold">
                      {activeNews.category}
                    </span>
                    <span className="px-2 py-0.5 rounded bg-black/65 text-white text-[10.5px] font-mono">
                      {activeNews.word_count} words
                    </span>
                  </div>
                  <div className="absolute bottom-2.5 left-3 right-3 text-white flex items-center justify-between text-[11px]">
                    <span className="font-semibold">{activeNews.department}</span>
                    <span className="font-mono text-amber-300">{activeNews.published_date}</span>
                  </div>
                </div>

                <h3 className="font-serif text-lg font-bold text-civic-900 leading-snug">
                  {activeNews.headline}
                </h3>
                <p className="text-xs text-ink/90 leading-relaxed text-justify">
                  {activeNews.summary}
                </p>
                <div className="p-2.5 rounded-lg bg-civic-50 border border-[#C6DEC9] text-[11.5px] text-civic-900">
                  <strong>Statutory Ref ({activeNews.go_ref}):</strong> {activeNews.impact_takeaway}
                </div>
              </div>
            ) : (
              <div className="p-8 text-center text-xs text-muted">Loading latest Telangana G.O. news...</div>
            )}
          </div>

          {newsItems.length > 0 && (
            <div className="px-5 py-3 bg-[#FAF8F1] border-t border-borderwarm flex items-center justify-between">
              <button
                type="button"
                onClick={() => setNewsIdx((prev) => (prev - 1 + newsItems.length) % newsItems.length)}
                className="btn-outline-civic px-3 py-1.5 text-xs inline-flex items-center gap-1"
              >
                <ChevronLeft className="w-3.5 h-3.5" /> Prev
              </button>
              <span className="text-[11px] font-mono font-semibold text-muted">
                Story {newsIdx + 1} of {newsItems.length}
              </span>
              <button
                type="button"
                onClick={() => setNewsIdx((prev) => (prev + 1) % newsItems.length)}
                className="btn-civic px-3.5 py-1.5 text-xs inline-flex items-center gap-1"
              >
                Next News <ChevronRight className="w-3.5 h-3.5" />
              </button>
            </div>
          )}
        </div>

        {/* Right 6 Cols: Official Gazette Orders, Circulars & Inter-Department Quick Access */}
        <div className="lg:col-span-6 gov-card overflow-hidden flex flex-col justify-between">
          <div>
            <div className="px-5 py-3.5 bg-civic-900 text-white flex items-center justify-between">
              <div className="flex items-center gap-2">
                <FileText className="w-4 h-4 text-amber-400" />
                <span className="text-xs font-bold uppercase tracking-wider">
                  Notified Government Orders (GOIR) &amp; Circulars
                </span>
              </div>
              <a
                href="http://127.0.0.1:8001/gazette"
                target="_blank"
                rel="noreferrer"
                className="text-[11px] font-bold text-amber-300 hover:underline inline-flex items-center gap-1"
              >
                e-Gazette Portal <ExternalLink className="w-3 h-3" />
              </a>
            </div>

            <div className="divide-y divide-borderwarm">
              {[
                {
                  go: 'G.O.Ms.No. 95, MA&UD (Plg.III)',
                  date: '21-03-2026',
                  title: 'Amendments to Telangana Building Rules — High-Rise Mandatory 10%+ TDR Bands & Podium Setbacks',
                  deptSlug: 'maud',
                },
                {
                  go: 'Memo Rc.No. 3455/MSB/2026',
                  date: '07-10-2026',
                  title: 'Telangana Fire Service Clarification — 15m Residential vs. 18m Commercial Provisional Fire NOC',
                  deptSlug: 'fire',
                },
                {
                  go: 'G.O.Ms.No. 99, MA&UD (HYDRAA)',
                  date: '19-07-2024 / 2026',
                  title: 'Enforcement of Full Tank Level (FTL) & 30m/9m Zero-Construction Buffers Across CURE Lakes & Nalas',
                  deptSlug: 'hydraa',
                },
                {
                  go: 'G.O.Ms.No. 101 & 102, MA&UD',
                  date: '14-08-2026',
                  title: 'Mandatory Grid-Tied Rooftop Solar PV (5.0 kWp/1000 sq.m) & 5% Dedicated EV Charging Parking Bays',
                  deptSlug: 'energy',
                },
                {
                  go: 'G.O.Ms.No. 168, MA&UD',
                  date: '07-04-2012',
                  title: 'Principal Telangana Building Rules — Setbacks, Road Widening Concessions, Parking & 10% Mortgage',
                  deptSlug: 'ghmc-cure',
                },
              ].map((row) => (
                <button
                  key={row.go}
                  type="button"
                  onClick={() => onOpenDepartment(row.deptSlug)}
                  className="w-full text-left px-5 py-3.5 hover:bg-civic-50/70 transition flex items-start justify-between gap-3"
                >
                  <div className="space-y-0.5">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="font-mono text-[11px] font-bold text-civic-800 bg-civic-100 px-2 py-0.5 rounded">
                        {row.go}
                      </span>
                      <span className="text-[11px] font-mono text-muted">{row.date}</span>
                    </div>
                    <p className="text-xs font-semibold text-ink leading-snug pt-0.5">{row.title}</p>
                  </div>
                  <ArrowRight className="w-4 h-4 text-civic-700 shrink-0 mt-1" />
                </button>
              ))}
            </div>
          </div>

          <div className="px-5 py-3 bg-[#FAF8F1] border-t border-borderwarm flex items-center justify-between text-xs">
            <span className="text-muted font-medium flex items-center gap-1.5">
              <Users className="w-3.5 h-3.5 text-civic-800" />
              Connected across {TELANGANA_DEPARTMENTS.length} State Secretariat Wings
            </span>
            <button
              type="button"
              onClick={() => onNavigate('DEPARTMENTS')}
              className="font-bold text-civic-800 hover:text-amber-700"
            >
              Browse All Departments &rarr;
            </button>
          </div>
        </div>
      </section>

      {/* SECTION 5: KEY STAKEHOLDER DEPARTMENTS QUICK BAR */}
      <section className="gov-card-warm p-5 space-y-3">
        <div className="flex items-center justify-between">
          <h3 className="text-xs font-bold uppercase tracking-wider text-civic-800 flex items-center gap-2">
            <Building2 className="w-4 h-4 text-amber-600" />
            Key Inter-Linked Telangana Government Stakeholder Wings
          </h3>
          <button
            type="button"
            onClick={() => onNavigate('DEPARTMENTS')}
            className="text-xs font-bold text-amber-700 hover:underline"
          >
            All 18 Departments &rarr;
          </button>
        </div>
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2.5">
          {['maud', 'ghmc-cure', 'hmda', 'hydraa', 'fire', 'igrs'].map((slug) => {
            const d = TELANGANA_DEPARTMENTS.find((x) => x.slug === slug);
            if (!d) return null;
            return (
              <button
                key={d.slug}
                type="button"
                onClick={() => onOpenDepartment(d.slug)}
                className="bg-white border border-borderwarm hover:border-civic-800 rounded-xl p-3 text-left transition shadow-sm group"
              >
                <span className="font-mono text-xs font-bold text-civic-800 group-hover:text-amber-700">
                  {d.code}
                </span>
                <p className="text-[11px] font-medium text-muted line-clamp-2 mt-1 leading-snug">
                  {d.name}
                </p>
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
};
