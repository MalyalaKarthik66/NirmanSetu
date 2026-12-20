import { GAZETTE_URL } from '../siteConfig';
import React, { useEffect, useState } from 'react';
import {
  ArrowRight,
  BellRing,
  Building2,
  CheckCircle2,
  ChevronLeft,
  ChevronRight,
  Crosshair,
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

const HERO_SLIDES = [
  {
    id: 'slide-1',
    badge: 'OFFICIAL CITIZEN PRE-SCRUTINY PORTAL • MA&UD, GOVT. OF TELANGANA',
    badgeTe: 'అధికారిక భవన నిర్మాణ ప్రీ-స్క్రూటినీ పోర్టల్ • తెలంగాణ ప్రభుత్వము',
    title: 'Single-Pass Building Plan Verification & Statutory Compliance Gateway',
    titleTe: 'ఏకీకృత భవన నిర్మాణ ప్లాన్ పరిశీలన & ప్రభుత్వ నిబంధనల పోర్టల్',
    desc: 'Verify residential, commercial, or high-rise building PDFs against consolidated Telangana Building Rules (G.O.168 to G.O.95), TGFD Fire NOCs, HYDRAA Lake FTL Buffers & Road Widening norms—with real Esri Satellite & 3D setback visualization.',
    image: '/gov/hyderabad_urban_corridor.jpg',
    primaryLabel: 'Verify Building Plan Documents',
    primaryRoute: 'UPLOAD' as PortalRoute,
    secondaryLabel: 'Daily Construction & G.O. News',
    secondaryRoute: 'NEWS' as PortalRoute,
  },
  {
    id: 'slide-2',
    badge: 'LIVE GIS SPATIAL SERVICES • TELANGANA DISTRICTS & CURE CORPORATIONS',
    badgeTe: 'లైవ్ జీఐఎస్ మ్యాప్ సేవలు • జిల్లాలు & మున్సిపల్ కార్పొరేషన్లు',
    title: 'Explore District Borders, CURE Municipalities & Lake FTL Buffers',
    titleTe: 'తెలంగాణ జిల్లాలు, కార్పొరేషన్లు & చెరువుల బఫర్ జోన్ల మ్యాప్',
    desc: 'Zoom into Hyderabad to inspect GHMC Core, Cyberabad MC, Malkajgiri MC & HMDA borders, or check L.B. Nagar, Gachibowli & Madhapur water bodies, major highways & malls with exact no-construction rules before buying land.',
    image: '/gov/hitec_city_skyline.jpg',
    primaryLabel: 'Open Telangana GIS Map',
    primaryRoute: 'MAP_TELANGANA' as PortalRoute,
    secondaryLabel: 'Local Site Constraints (GPS)',
    secondaryRoute: 'MAP_LOCALITY' as PortalRoute,
  },
  {
    id: 'slide-3',
    badge: 'TRANSPARENT URBAN GOVERNANCE • LIVE e-GAZETTE SYNC',
    badgeTe: 'పారదర్శక పట్టణ పాలన • లైవ్ ఈ-గెజిట్ సమన్వయం',
    title: 'Always Synced with the Latest Government Orders & Amendments',
    titleTe: 'తాజా ప్రభుత్వ ఉత్తర్వులు & సవరణలతో ఎల్లప్పుడూ అనుసంధానం',
    desc: 'Whenever MA&UD publishes an Extraordinary G.O. amending Fire NOC thresholds, TDR bands, Rooftop Solar PV, or EV Charging mandates, NirmanSetu syncs the rule engine and surfaces concise 60–100 word daily news updates.',
    image: '/gov/charminar_hyderabad.jpg',
    primaryLabel: 'Read Daily 60–100 Word News',
    primaryRoute: 'NEWS' as PortalRoute,
    secondaryLabel: 'Browse 18 Departments',
    secondaryRoute: 'DEPARTMENTS' as PortalRoute,
  },
];

const LATEST_NOTIFICATIONS = [
  { date: '19 Dec 2026', text: 'G.O.Ms.No. 95 (MA&UD): Mandatory 10%+ digital TDR utilization enforced for buildings > 10 floors.', tag: 'G.O. UPDATE' },
  { date: '18 Dec 2026', text: 'New GIS Services 03 & 04 launched — District/CURE Municipality borders & L.B. Nagar site constraint layers.', tag: 'NEW SERVICE' },
  { date: '17 Dec 2026', text: 'TGFD Memo Rc.No. 3455/MSB/2026: Provisional Fire NOC strictly verified above 15m residential & 18m commercial.', tag: 'CIRCULAR' },
  { date: '16 Dec 2026', text: 'HYDRAA G.O.Ms.No. 99: 30m FTL zero-construction buffer geofenced for lakes ≥ 10 Ha inside ORR.', tag: 'HYDRAA' },
  { date: '14 Dec 2026', text: 'G.O.Ms.No. 101 & 102: Rooftop Solar PV (5 kWp/1000 sq.m) & 5% EV bays linked to Occupancy Certificate.', tag: 'SUSTAINABILITY' },
  { date: '12 Dec 2026', text: 'Bhu Bharati & IGRS Section 22-A prohibited land checks integrated into Sale Deed pre-scrutiny.', tag: 'IGRS / LAND' },
  { date: '10 Dec 2026', text: 'TG-RERA Advisory: Projects > 500 sq.m or > 8 units must disclose permit & 10% mortgage registration.', tag: 'RERA' },
  { date: '08 Dec 2026', text: 'AAI CCZM Notification: Verify AMSL top elevation cap before high-rise submissions near RGIA/Begumpet.', tag: 'AVIATION' },
];

export const HomeView: React.FC<HomeViewProps> = ({
  onNavigate,
  onOpenDepartment,
  onOpenChat,
  lang,
}) => {
  const [slideIdx, setSlideIdx] = useState(0);
  const [newsItems, setNewsItems] = useState<GovNewsItem[]>([]);
  const [newsIdx, setNewsIdx] = useState(0);

  useEffect(() => {
    fetchGovNews('ALL')
      .then((res) => setNewsItems(res.items || []))
      .catch(() => null);
  }, []);

  useEffect(() => {
    const timer = setInterval(() => {
      setSlideIdx((prev) => (prev + 1) % HERO_SLIDES.length);
    }, 6500);
    return () => clearInterval(timer);
  }, []);

  const slide = HERO_SLIDES[slideIdx];
  const activeNews = newsItems[newsIdx] || null;

  return (
    <div className="space-y-9">
      {/* SECTION 1: TRANSLUCENT SLIDING HERO CAROUSEL + LEADERSHIP & SCROLLABLE NOTIFICATIONS */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-5 items-stretch">
        {/* Left 8 Columns: Translucent Image Sliding Carousel (telangana.gov.in style) */}
        <div className="lg:col-span-8 rounded-2xl overflow-hidden border border-borderwarm shadow-md bg-civic-900 text-white relative flex flex-col justify-between min-h-[420px]">
          <img
            key={slide.id}
            src={slide.image}
            alt={slide.title}
            className="absolute inset-0 w-full h-full object-cover opacity-35 transition-opacity duration-700"
          />
          <div className="absolute inset-0 bg-gradient-to-r from-[#0C1E15]/92 via-[#14261E]/82 to-[#1F3A2D]/60" />

          {/* Prev / Next Carousel Controls (Desktop/Tablet) */}
          <button
            type="button"
            onClick={() => setSlideIdx((p) => (p - 1 + HERO_SLIDES.length) % HERO_SLIDES.length)}
            aria-label="Previous hero slide"
            className="hidden sm:flex absolute left-3 top-1/2 -translate-y-1/2 z-10 w-8 h-8 rounded-full bg-black/35 hover:bg-amber-600/90 border border-white/25 text-white items-center justify-center transition"
          >
            <ChevronLeft className="w-4 h-4" />
          </button>
          <button
            type="button"
            onClick={() => setSlideIdx((p) => (p + 1) % HERO_SLIDES.length)}
            aria-label="Next hero slide"
            className="hidden sm:flex absolute right-3 top-1/2 -translate-y-1/2 z-10 w-8 h-8 rounded-full bg-black/35 hover:bg-amber-600/90 border border-white/25 text-white items-center justify-center transition"
          >
            <ChevronRight className="w-4 h-4" />
          </button>

          <div className="relative px-4 sm:px-12 pt-6 sm:pt-8 pb-5 sm:pb-6 space-y-3.5 sm:space-y-4">
            <div className="inline-flex items-center gap-2 px-2.5 sm:px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/50 text-amber-300 text-[10px] sm:text-[11px] font-bold tracking-wide">
              <ShieldCheck className="w-3.5 h-3.5 shrink-0" />
              <span>{lang === 'EN' ? slide.badge : slide.badgeTe}</span>
            </div>

            <h1 className="font-serif text-2xl sm:text-3xl md:text-4xl font-bold leading-tight text-white max-w-2xl">
              {lang === 'EN' ? slide.title : slide.titleTe}
            </h1>

            <p className="text-xs sm:text-sm md:text-[15px] text-[#E0EFE6] leading-relaxed max-w-2xl bg-black/20 backdrop-blur-[2px] rounded-xl p-3 border border-white/10">
              {slide.desc}
            </p>

            <div className="flex flex-col sm:flex-row flex-wrap items-stretch sm:items-center gap-2.5 sm:gap-3 pt-1">
              <button
                type="button"
                onClick={() => onNavigate(slide.primaryRoute)}
                className="px-4 sm:px-5 py-2.5 rounded-xl bg-amber-600 hover:bg-amber-500 text-white text-xs sm:text-sm font-bold inline-flex items-center justify-center gap-2 shadow-lg transition"
              >
                <FileUp className="w-4 h-4 shrink-0" />
                {slide.primaryLabel}
                <ArrowRight className="w-4 h-4 shrink-0" />
              </button>
              <button
                type="button"
                onClick={() => onNavigate(slide.secondaryRoute)}
                className="px-4 py-2.5 rounded-xl bg-white/15 hover:bg-white/25 border border-white/30 text-white text-xs sm:text-sm font-bold inline-flex items-center justify-center gap-2 backdrop-blur-sm transition"
              >
                {slide.secondaryLabel}
              </button>
            </div>

            {/* Carousel Slide Dots + Mobile Prev/Next */}
            <div className="flex items-center justify-between sm:justify-start gap-2 pt-2">
              <div className="flex items-center gap-2">
                {HERO_SLIDES.map((s, idx) => (
                  <button
                    key={s.id}
                    type="button"
                    aria-label={`Go to slide ${idx + 1}`}
                    onClick={() => setSlideIdx(idx)}
                    className={`h-2 rounded-full transition-all ${
                      slideIdx === idx ? 'w-8 bg-amber-400' : 'w-2.5 bg-white/40 hover:bg-white/75'
                    }`}
                  />
                ))}
                <span className="ml-2 text-[11px] font-mono text-amber-200/90">
                  {slideIdx + 1} / {HERO_SLIDES.length}
                </span>
              </div>
              <div className="flex sm:hidden items-center gap-1.5">
                <button
                  type="button"
                  onClick={() => setSlideIdx((p) => (p - 1 + HERO_SLIDES.length) % HERO_SLIDES.length)}
                  aria-label="Previous slide"
                  className="w-7 h-7 rounded-full bg-black/40 border border-white/25 text-white flex items-center justify-center"
                >
                  <ChevronLeft className="w-3.5 h-3.5" />
                </button>
                <button
                  type="button"
                  onClick={() => setSlideIdx((p) => (p + 1) % HERO_SLIDES.length)}
                  aria-label="Next slide"
                  className="w-7 h-7 rounded-full bg-black/40 border border-white/25 text-white flex items-center justify-center"
                >
                  <ChevronRight className="w-3.5 h-3.5" />
                </button>
              </div>
            </div>
          </div>

          {/* Bottom Governance Metrics Strip */}
          <div className="relative bg-[#0B1B13]/92 border-t border-civic-700/80 px-6 py-3 grid grid-cols-2 sm:grid-cols-4 gap-4">
            {[
              { k: 'GHMC • CMC • MMC', v: '3 CURE Corporations + HMDA' },
              { k: '4 Citizen Services', v: 'Verify • News • 2 GIS Maps' },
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

        {/* Right 4 Columns: Official Leadership Cards + Scrollable Latest Notifications Bullet Panel */}
        <div className="lg:col-span-4 flex flex-col gap-3">
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-1 gap-2.5">
            <div className="gov-card p-3 border-t-4 border-t-civic-800 flex items-center gap-3">
              <img
                src="/gov/cm_revanth_reddy.png"
                alt="Sri A. Revanth Reddy, Hon'ble Chief Minister of Telangana"
                className="w-16 h-18 rounded-lg object-cover object-top border-2 border-amber-500 shrink-0"
              />
              <div>
                <span className="text-[9.5px] font-bold uppercase px-1.5 py-0.5 rounded bg-civic-100 text-civic-900">
                  Hon&apos;ble Chief Minister
                </span>
                <h2 className="font-serif text-base font-bold text-civic-900 leading-tight mt-0.5">
                  Sri A. Revanth Reddy
                </h2>
                <p className="text-[11px] font-semibold text-amber-800">Minister for MA&amp;UD, Telangana</p>
              </div>
            </div>

            <div className="gov-card p-3 border-t-4 border-t-amber-600 flex items-center gap-3">
              <img
                src="/gov/dycm_bhatti_vikramarka.png"
                alt="Sri Mallu Bhatti Vikramarka, Hon'ble Deputy Chief Minister of Telangana"
                className="w-16 h-18 rounded-lg object-cover object-top border-2 border-civic-700 shrink-0"
              />
              <div>
                <span className="text-[9.5px] font-bold uppercase px-1.5 py-0.5 rounded bg-amber-50 text-amber-900">
                  Hon&apos;ble Deputy Chief Minister
                </span>
                <h2 className="font-serif text-base font-bold text-civic-900 leading-tight mt-0.5">
                  Sri Mallu Bhatti Vikramarka
                </h2>
                <p className="text-[11px] font-semibold text-civic-800">Finance, Planning &amp; Energy</p>
              </div>
            </div>
          </div>

          {/* Right-Side Scrollable Latest Notifications & Circulars Container */}
          <div className="gov-card overflow-hidden flex-1 flex flex-col border-t-4 border-t-civic-900">
            <div className="px-3.5 py-2 bg-civic-900 text-white flex items-center justify-between">
              <span className="text-[11px] font-bold uppercase tracking-wider inline-flex items-center gap-1.5">
                <BellRing className="w-3.5 h-3.5 text-amber-400" />
                Latest Notifications &amp; Circulars
              </span>
              <button
                type="button"
                onClick={() => onNavigate('NEWS')}
                className="text-[10.5px] font-bold text-amber-300 hover:underline"
              >
                View All &rarr;
              </button>
            </div>
            <ul className="p-3 space-y-2 overflow-y-auto max-h-[168px] text-[11px] divide-y divide-borderwarm/70">
              {LATEST_NOTIFICATIONS.map((n, i) => (
                <li key={i} className={`${i > 0 ? 'pt-2' : ''} flex items-start gap-2`}>
                  <span className="w-1.5 h-1.5 rounded-full bg-amber-600 shrink-0 mt-1.5" />
                  <div className="space-y-0.5">
                    <div className="flex items-center gap-1.5 flex-wrap">
                      <span className="font-mono text-[9.5px] font-bold px-1.5 py-0.5 rounded bg-civic-100 text-civic-900">
                        {n.tag}
                      </span>
                      <span className="font-mono text-[9.5px] text-muted">{n.date}</span>
                    </div>
                    <p className="text-ink leading-snug">{n.text}</p>
                  </div>
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      {/* SECTION 2: 4 ACTIVE CITIZEN ONLINE SERVICES */}
      <section className="space-y-4">
        <div className="flex flex-wrap items-end justify-between gap-3 border-b border-borderwarm pb-2.5">
          <div>
            <p className="text-[11px] font-bold uppercase tracking-widest text-amber-700">
              Online Citizen e-Services • Municipal Administration &amp; Urban Development
            </p>
            <h2 className="font-serif text-2xl sm:text-3xl font-bold text-civic-900">
              4 Digital Urban Planning, GIS &amp; Compliance Services
            </h2>
          </div>
          <button
            type="button"
            onClick={() => onNavigate('SERVICES')}
            className="text-xs font-bold text-civic-800 hover:text-amber-700 inline-flex items-center gap-1"
          >
            View Complete Services Catalogue <ArrowRight className="w-3.5 h-3.5" />
          </button>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
          <div className="gov-card p-5 border-t-4 border-t-civic-800 flex flex-col justify-between space-y-4 hover:shadow-md transition">
            <div className="space-y-2.5">
              <div className="flex items-center justify-between">
                <div className="w-10 h-10 rounded-xl bg-civic-800 text-white flex items-center justify-center">
                  <FileCheck2 className="w-5 h-5" />
                </div>
                <span className="text-[10px] font-bold uppercase px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-900">
                  Service 01 • Active
                </span>
              </div>
              <h3 className="font-serif text-lg font-bold text-civic-900">
                Pre-Submission Plan Verification
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                Upload PDFs for instant G.O.168 / G.O.95 scrutiny, Esri Satellite &amp; 3D setback map, and fee check.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('UPLOAD')}
              className="btn-civic w-full py-2 px-3 text-xs inline-flex items-center justify-center gap-1.5"
            >
              Verify Documents <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="gov-card p-5 border-t-4 border-t-amber-600 flex flex-col justify-between space-y-4 hover:shadow-md transition">
            <div className="space-y-2.5">
              <div className="flex items-center justify-between">
                <div className="w-10 h-10 rounded-xl bg-amber-600 text-white flex items-center justify-center">
                  <Newspaper className="w-5 h-5" />
                </div>
                <span className="text-[10px] font-bold uppercase px-2 py-0.5 rounded-full bg-amber-100 text-amber-900">
                  Service 02 • Daily
                </span>
              </div>
              <h3 className="font-serif text-lg font-bold text-civic-900">
                Construction &amp; G.O. News Feed
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                Crisp 60–100 word daily news cards on new Telangana G.O.s, Fire NOCs, HYDRAA &amp; RERA rules.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('NEWS')}
              className="w-full py-2 px-3 rounded-lg bg-amber-600 hover:bg-amber-700 text-white font-bold text-xs inline-flex items-center justify-center gap-1.5 transition"
            >
              Read Short News <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="gov-card p-5 border-t-4 border-t-sky-700 flex flex-col justify-between space-y-4 hover:shadow-md transition">
            <div className="space-y-2.5">
              <div className="flex items-center justify-between">
                <div className="w-10 h-10 rounded-xl bg-sky-700 text-white flex items-center justify-center">
                  <Map className="w-5 h-5" />
                </div>
                <span className="text-[10px] font-bold uppercase px-2 py-0.5 rounded-full bg-sky-100 text-sky-900">
                  Service 03 • GIS
                </span>
              </div>
              <h3 className="font-serif text-lg font-bold text-civic-900">
                Telangana Jurisdiction GIS Map
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                District borders, zoom-aware GHMC / Cyberabad / Malkajgiri divisions &amp; blue lake FTL buffers.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('MAP_TELANGANA')}
              className="w-full py-2 px-3 rounded-lg bg-sky-700 hover:bg-sky-800 text-white font-bold text-xs inline-flex items-center justify-center gap-1.5 transition"
            >
              Open State Map <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="gov-card p-5 border-t-4 border-t-emerald-700 flex flex-col justify-between space-y-4 hover:shadow-md transition">
            <div className="space-y-2.5">
              <div className="flex items-center justify-between">
                <div className="w-10 h-10 rounded-xl bg-emerald-700 text-white flex items-center justify-center">
                  <Crosshair className="w-5 h-5" />
                </div>
                <span className="text-[10px] font-bold uppercase px-2 py-0.5 rounded-full bg-emerald-100 text-emerald-900">
                  Service 04 • GPS
                </span>
              </div>
              <h3 className="font-serif text-lg font-bold text-civic-900">
                Local Site Constraints Explorer
              </h3>
              <p className="text-xs text-muted leading-relaxed">
                L.B. Nagar &amp; live GPS view — click lakes, highways, or malls for no-build buffer rules.
              </p>
            </div>
            <button
              type="button"
              onClick={() => onNavigate('MAP_LOCALITY')}
              className="w-full py-2 px-3 rounded-lg bg-emerald-700 hover:bg-emerald-800 text-white font-bold text-xs inline-flex items-center justify-center gap-1.5 transition"
            >
              Explore Constraints <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>
        </div>
      </section>

      {/* SECTION 3: WHO APPROVES YOUR BUILDING PLAN? */}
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
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={onOpenChat}
              className="btn-civic px-3.5 py-2 text-xs inline-flex items-center gap-1.5"
            >
              Ask AI Helpdesk
            </button>
            <button
              type="button"
              onClick={() => onNavigate('OFFICER')}
              className="btn-outline-civic px-3.5 py-2 text-xs inline-flex items-center gap-1.5"
            >
              <Scale className="w-3.5 h-3.5 text-civic-800" />
              Officer Escalation Desk
            </button>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-4">
          {[
            {
              tier: 'Category A • Instant Registration',
              threshold: 'Plot ≤ 200 sq.m & Height ≤ 10m (G+2)',
              authority: 'Automated BuildNow Digital Registry (ULB / Corporation)',
              sla: 'Instant Online Certificate',
              details:
                'Plots up to 75 sq.yd pay ₹1 token fee; plots 75 sq.yd – 200 sq.m receive instant registration upon deed & setback declaration upload.',
            },
            {
              tier: 'Category B • Self-Certification',
              threshold: 'Plot 200 – 500 sq.m & Height ≤ 10m (Residential)',
              authority: 'Zonal Assistant City Planner (ACP) — GHMC / CMC / MMC',
              sla: 'Instant Permit (15-Day Post-Audit)',
              details:
                'Licensed Architect & Owner jointly self-certify G.O.168 setbacks; municipal town planning verifies on-site plinth.',
            },
            {
              tier: 'Category C • Single-Window Scrutiny',
              threshold: 'Plot > 500 sq.m or Height 10m – 15m (Non-MSB)',
              authority: 'Municipal Commissioner / Chief City Planner or HMDA',
              sla: '21-Day Statutory Single Window',
              details:
                'Technical scrutiny of Master Plan land use, road-widening surrender, parking %, Cool Roof SRI ≥ 78, Solar & EV bays.',
            },
            {
              tier: 'Category D • High-Rise / MSB Committee',
              threshold: 'Height > 15m (Residential) or > 18m (Commercial)',
              authority: 'MSB Technical Committee (GHMC / HMDA) + TGFD & AAI',
              sla: '21–30 Days Multi-Agency NOC',
              details:
                'Requires Provisional Fire NOC (Memo 3455/MSB/2026), AAI CCZM NOC, Soil Test & Mandatory 10%+ TDR above 10 floors.',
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
              <div className="pt-2 border-t border-borderwarm flex items-center gap-1 text-[11px] font-semibold text-civic-800">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-700" />
                SLA: {cat.sla}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* SECTION 4: SHORT NEWS PREVIEW + OFFICIAL CIRCULARS */}
      <section className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
        <div className="lg:col-span-6 gov-card overflow-hidden flex flex-col justify-between">
          <div>
            <div className="px-5 py-3.5 bg-civic-800 text-white flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Newspaper className="w-4 h-4 text-amber-400" />
                <span className="text-xs font-bold uppercase tracking-wider">
                  Daily Construction &amp; G.O. Short News (60–100 Words)
                </span>
              </div>
              <button type="button" onClick={() => onNavigate('NEWS')} className="text-[11px] font-bold text-amber-300 hover:underline">
                Full Reader &rarr;
              </button>
            </div>

            {activeNews ? (
              <div className="p-5 space-y-3">
                <div className="relative h-40 rounded-xl overflow-hidden border border-borderwarm">
                  <img src={activeNews.image_url} alt={activeNews.headline} className="w-full h-full object-cover" />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/75 via-black/20 to-transparent" />
                  <div className="absolute top-2.5 left-2.5 flex items-center gap-1.5">
                    <span className="px-2.5 py-0.5 rounded bg-amber-600 text-white text-[10.5px] font-bold">
                      {activeNews.category}
                    </span>
                    <span className="px-2 py-0.5 rounded bg-black/65 text-white text-[10.5px] font-mono">
                      {activeNews.word_count} words
                    </span>
                  </div>
                </div>
                <h3 className="font-serif text-lg font-bold text-civic-900 leading-snug">{activeNews.headline}</h3>
                <p className="text-xs text-ink/90 leading-relaxed text-justify">{activeNews.summary}</p>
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
                href={GAZETTE_URL}
                target="_blank"
                rel="noreferrer"
                className="text-[11px] font-bold text-amber-300 hover:underline inline-flex items-center gap-1"
              >
                e-Gazette Portal <ExternalLink className="w-3 h-3" />
              </a>
            </div>
            <div className="divide-y divide-borderwarm">
              {[
                { go: 'G.O.Ms.No. 95, MA&UD', date: '21-03-2026', title: 'High-Rise Mandatory 10%+ TDR Bands & Podium Setbacks', deptSlug: 'maud' },
                { go: 'Memo Rc.No. 3455/MSB/2026', date: '07-10-2026', title: '15m Residential vs. 18m Commercial Provisional Fire NOC', deptSlug: 'fire' },
                { go: 'G.O.Ms.No. 99, MA&UD', date: '19-07-2024', title: 'HYDRAA Lake FTL & 30m/9m Zero-Construction Buffers', deptSlug: 'hydraa' },
                { go: 'G.O.Ms.No. 101 & 102', date: '14-08-2026', title: 'Rooftop Solar PV (5 kWp/1000 sq.m) & 5% EV Charging Bays', deptSlug: 'energy' },
                { go: 'G.O.Ms.No. 168, MA&UD', date: '07-04-2012', title: 'Principal Building Rules — Setbacks, Parking & 10% Mortgage', deptSlug: 'ghmc-cure' },
              ].map((row) => (
                <button
                  key={row.go}
                  type="button"
                  onClick={() => onOpenDepartment(row.deptSlug)}
                  className="w-full text-left px-5 py-3 hover:bg-civic-50/70 transition flex items-start justify-between gap-3"
                >
                  <div>
                    <span className="font-mono text-[11px] font-bold text-civic-800 bg-civic-100 px-2 py-0.5 rounded">
                      {row.go}
                    </span>
                    <span className="ml-2 text-[11px] font-mono text-muted">{row.date}</span>
                    <p className="text-xs font-semibold text-ink mt-1">{row.title}</p>
                  </div>
                  <ArrowRight className="w-4 h-4 text-civic-700 shrink-0 mt-1" />
                </button>
              ))}
            </div>
          </div>

          <div className="px-5 py-3 bg-[#FAF8F1] border-t border-borderwarm flex items-center justify-between text-xs">
            <span className="text-muted font-medium flex items-center gap-1.5">
              <Users className="w-3.5 h-3.5 text-civic-800" />
              {TELANGANA_DEPARTMENTS.length} State Secretariat Wings Linked
            </span>
            <button type="button" onClick={() => onNavigate('DEPARTMENTS')} className="font-bold text-civic-800 hover:text-amber-700">
              All Departments &rarr;
            </button>
          </div>
        </div>
      </section>

      {/* SECTION 5: QUICK STAKEHOLDER WING BAR */}
      <section className="gov-card-warm p-5 space-y-3">
        <h3 className="text-xs font-bold uppercase tracking-wider text-civic-800 flex items-center gap-2">
          <Building2 className="w-4 h-4 text-amber-600" />
          Key Telangana Government Stakeholder Wings
        </h3>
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
                <p className="text-[11px] font-medium text-muted line-clamp-2 mt-1 leading-snug">{d.name}</p>
              </button>
            );
          })}
        </div>
      </section>
    </div>
  );
};
