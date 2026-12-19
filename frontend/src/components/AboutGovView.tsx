import React from 'react';
import { CheckCircle2, FileUp, Landmark, Scale, ShieldCheck } from 'lucide-react';
import type { PortalRoute } from './GovHeader';

interface AboutGovViewProps {
  onNavigate: (route: PortalRoute) => void;
}

export const AboutGovView: React.FC<AboutGovViewProps> = ({ onNavigate }) => {
  return (
    <div className="space-y-8">
      {/* Top Government Banner */}
      <div className="rounded-2xl bg-civic-900 text-white p-7 sm:p-9 border-b-4 border-amber-500 relative overflow-hidden">
        <img
          src="/gov/kakatiya_arch.jpg"
          alt="Telangana Heritage"
          className="absolute inset-0 w-full h-full object-cover opacity-15"
        />
        <div className="relative max-w-3xl space-y-2.5">
          <p className="text-xs font-bold uppercase tracking-widest text-amber-300">
            Government of Telangana • Municipal Administration &amp; Urban Development (MA&amp;UD)
          </p>
          <h1 className="font-serif text-3xl sm:text-4xl font-bold text-white">
            About NirmanSetu (నిర్మాణ సేతు) &amp; Urban Regulatory Mandate
          </h1>
          <p className="text-sm text-[#D8EAE0] leading-relaxed">
            An official citizen-centric pre-submission building plan scrutiny and statutory intelligence initiative
            designed to unify Telangana&apos;s Development Control Regulations into a transparent, single-pass digital verification gateway.
          </p>
        </div>
      </div>

      {/* Vision, Mandate & State Leadership */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <div className="lg:col-span-8 space-y-6">
          <div className="gov-card p-6 space-y-3">
            <h2 className="font-serif text-xl font-bold text-civic-900 border-b border-borderwarm pb-2 flex items-center gap-2">
              <Landmark className="w-5 h-5 text-civic-800" />
              1. Background &amp; Citizen Charter Objective
            </h2>
            <p className="text-sm text-ink leading-relaxed text-justify">
              Across rapidly urbanizing Telangana—spanning Greater Hyderabad (GHMC), Cyberabad (CMC), Malkajgiri (MMC),
              HMDA, and 140+ Urban Local Bodies—building permissions are governed by principal statutory rules under{' '}
              <strong>G.O.Ms.No. 168 (2012)</strong> alongside periodic amendments such as{' '}
              <strong>G.O.Ms.No. 95 (2026)</strong>, <strong>TGFD Fire Circular Memo Rc.No. 3455/MSB/2026</strong>,{' '}
              <strong>G.O.Ms.No. 99 (HYDRAA Lake &amp; Nala Protection)</strong>, Cool Roof mandates, and Aviation (AAI) funnels.
            </p>
            <p className="text-sm text-ink leading-relaxed text-justify">
              <strong>NirmanSetu</strong> empowers individual homeowners, licensed architects, structural engineers, and
              developers to pre-verify their complete document bundle before formal submission on TG-bPASS / BuildNow.
              Every applicable rule is checked deterministically using its latest superseding Government Order, clearly
              explaining any deficiency with exact clause citations while routing uncodified edge cases directly to a
              Town Planning Officer without guesswork.
            </p>
          </div>

          {/* Statutory Evolution Timeline Table */}
          <div className="gov-card p-6 space-y-4">
            <h2 className="font-serif text-xl font-bold text-civic-900 border-b border-borderwarm pb-2 flex items-center gap-2">
              <Scale className="w-5 h-5 text-amber-700" />
              2. Statutory Framework &amp; Supersession Hierarchy
            </h2>
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse text-xs">
                <thead>
                  <tr className="bg-civic-50 text-civic-900 border-y border-borderwarm">
                    <th className="py-2.5 px-3 font-bold">Act / Government Order</th>
                    <th className="py-2.5 px-3 font-bold">Issuing Authority</th>
                    <th className="py-2.5 px-3 font-bold">Scope Enforced in NirmanSetu</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-borderwarm">
                  {[
                    [
                      'G.O.Ms.No. 168, MA&UD (2012)',
                      'MA&UD Dept',
                      'Principal Building Rules: Road-width height caps, all-round setbacks, parking %, stilt/cellar, 10% mortgage.',
                    ],
                    [
                      'Telangana Municipalities Act, 2019',
                      'State Legislature',
                      'Instant Registration (≤200 sq.m), Self-Certification (200–500 sq.m) & 21-day Single-Window SLA.',
                    ],
                    [
                      'G.O.Ms.No. 99 (HYDRAA Charter)',
                      'MA&UD & HYDRAA',
                      'Strict 30m / 9m Lake FTL & storm-water Nala zero-construction buffer enforcement inside ORR.',
                    ],
                    [
                      'G.O.Ms.No. 55 & 264 (2026)',
                      'MA&UD Dept',
                      'CURE Zone jurisdiction routing across GHMC, Cyberabad Municipal Corp & Malkajgiri Municipal Corp.',
                    ],
                    [
                      'G.O.Ms.No. 95 (21-03-2026)',
                      'MA&UD Dept',
                      'Superseding high-rise mandatory 10%+ TDR utilization bands above 10 floors & podium step-backs.',
                    ],
                    [
                      'Memo Rc.No. 3455/MSB/2026',
                      'Telangana Fire Dept',
                      'Harmonized >15m Residential and >18m Commercial Provisional Fire NOC & 6m driveway triggers.',
                    ],
                  ].map(([go, auth, scope]) => (
                    <tr key={go} className="hover:bg-civic-50/50">
                      <td className="py-2.5 px-3 font-mono font-bold text-civic-900">{go}</td>
                      <td className="py-2.5 px-3 font-semibold text-amber-800">{auth}</td>
                      <td className="py-2.5 px-3 text-ink">{scope}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>

        {/* Right Column: Governance Principles & Website Compliance Policies */}
        <div className="lg:col-span-4 space-y-5">
          <div className="gov-card p-5 space-y-3 border-t-4 border-t-civic-800">
            <h3 className="font-serif text-lg font-bold text-civic-900 flex items-center gap-2">
              <ShieldCheck className="w-5 h-5 text-emerald-700" />
              Core Governance Guarantees
            </h3>
            <ul className="space-y-2.5 text-xs text-ink">
              {[
                'Zero Numerical Hallucination: All setbacks, TDR slabs, buffers & fees are computed by deterministic statutory logic.',
                'Latest Amendment Priority: Newer G.O.s automatically supersede conflicting older schedules.',
                'Mandatory Human Officer Escalation: Unusual plots, heritage/defence zones & land-use conflicts are routed to Town Planning Officers.',
                'Live e-Gazette Synchronization: Newly gazetted G.O. PDFs update active rule thresholds with full audit trail.',
              ].map((pt) => (
                <li key={pt} className="flex items-start gap-2 leading-relaxed">
                  <CheckCircle2 className="w-4 h-4 text-emerald-700 shrink-0 mt-0.5" />
                  <span>{pt}</span>
                </li>
              ))}
            </ul>
            <button
              type="button"
              onClick={() => onNavigate('UPLOAD')}
              className="btn-civic w-full py-2.5 px-4 text-xs inline-flex items-center justify-center gap-2 mt-2"
            >
              <FileUp className="w-4 h-4" />
              Start Pre-Submission Verification
            </button>
          </div>

          <div className="gov-card-warm p-5 space-y-2.5 text-xs text-muted">
            <h3 className="text-sm font-bold text-civic-900">GIGW, Accessibility &amp; Legal Disclaimer</h3>
            <p className="leading-relaxed">
              This portal adheres to Guidelines for Indian Government Websites (GIGW 3.0) and WCAG 2.1 Level AA
              standards, offering keyboard navigation, text-size scaling, high-contrast mode, and bilingual headers.
            </p>
            <p className="leading-relaxed">
              Pre-submission compliance dossiers assist citizens in curing deficiencies prior to filing; final statutory
              building permission is issued through the designated Municipal Commissioner / Metropolitan Commissioner.
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};
