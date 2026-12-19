import React, { useEffect, useState } from 'react';
import { ChevronRight, FileCheck2, Home } from 'lucide-react';
import { evaluateCompliance, fetchHealth } from './api';
import { AboutGovView } from './components/AboutGovView';
import { AccessibilityWidget } from './components/AccessibilityWidget';
import { ContactsGovView } from './components/ContactsGovView';
import { DepartmentsView } from './components/DepartmentsView';
import { GovFooter } from './components/GovFooter';
import { GovHeader, type PortalRoute } from './components/GovHeader';
import { HomeView } from './components/HomeView';
import { LocalityConstraintMapView } from './components/LocalityConstraintMapView';
import { NewsFeedView } from './components/NewsFeedView';
import { OfficerDeskView } from './components/OfficerDeskView';
import { RagChatDrawer } from './components/RagChatDrawer';
import { ReportView } from './components/ReportView';
import { ServicesHubView } from './components/ServicesHubView';
import { TelanganaJurisdictionMapView } from './components/TelanganaJurisdictionMapView';
import { UploadVerifyView } from './components/UploadVerifyView';
import { TELANGANA_DEPARTMENTS } from './data/govDepartmentsData';
import type { ComplianceReport, ProvenanceField } from './types';

export const DEFAULT_DRAFT = {
  plot: {
    project_title: 'New Hyderabad Building Permit Application',
    applicant_name: 'Sri K. Srinivas Rao',
    district: 'Rangareddy',
    mandal: 'Serilingampally',
    revenue_village: 'Gachibowli',
    locality: 'Gachibowli',
    survey_no: 'Sy.No. 124/A',
    plot_no: 'Plot 18',
    master_plan_zone: 'R1_CONTIGUOUS_URBAN',
    in_erstwhile_mch_core: false,
    in_orrgc_1km_belt: false,
    in_skyscraper_zone: false,
    in_rci_drdl_1500m_zone: false,
    in_banjara_or_jubilee_hills_ward8: false,
    banjara_jubilee_subzone: 'NONE',
    gross_plot_area_sqm: 500.0,
    road_widening_surrender_sqm: 0.0,
    plot_width_m: 20.0,
    plot_depth_m: 25.0,
    plot_polygon_shape: 'RECTANGULAR',
    natural_terrain_slope_pct: 2.0,
    has_rock_formation_grading: false,
    layout_status: 'APPROVED_LAYOUT',
    registered_sale_deed_date: '2018-06-15',
    road_width_value: 40.0,
    road_width_unit: 'FT',
    provides_7m_service_road: true,
    abuts_water_body: false,
    water_body_type: 'NONE',
    water_body_preliminary_disputed: false,
    water_buffer_provided_m: 0.0,
    distance_from_water_body_ftl_to_building_m: null,
  },
  building: {
    occupancy_category: 'RESIDENTIAL_APARTMENT',
    novel_use_description: null,
    dwelling_units_count: 10,
    num_cellars: 0,
    has_stilt_floor: true,
    stilt_height_m: 2.75,
    has_podium_parking: false,
    podium_floors_count: 0,
    podium_height_m: 0.0,
    podium_setback_all_round_m: 7.0,
    tower_stepback_from_podium_edge_m: 3.0,
    above_ground_habitable_floors: 5,
    total_above_ground_floors_incl_podium: null,
    height_excl_stilt_or_podium_m: 15.0,
    total_physical_height_m: 17.75,
    building_length_m: 28.0,
    plinth_ground_coverage_sqm: 260.0,
    total_habitable_bua_sqm: 1300.0,
    commercial_component_bua_sqm: 0.0,
    residential_component_bua_sqm: 1300.0,
    bua_up_to_15m_sqm: 0.0,
    bua_gt_15m_to_17_floors_sqm: 0.0,
    bua_above_17_floors_sqm: 0.0,
    bua_floors_11_to_20_sqm: 0.0,
    bua_above_20_floors_sqm: 0.0,
    front_setback_m: 3.0,
    rear_setback_m: 3.5,
    side1_setback_m: 3.5,
    side2_setback_m: 3.5,
    tot_lot_area_sqm: 0.0,
    tot_lot_min_width_m: 3.2,
    provided_parking_area_sqm: 420.0,
    visitors_parking_area_sqm: 42.0,
    cellar_setback_from_boundary_m: 2.0,
    uses_tdr: false,
    tdr_submitted_at_permit_sqm: 0.0,
    has_ev_charging_provision: true,
    ev_charging_bays_pct_provided: 12.0,
    rooftop_solar_kwp_provided: 25.0,
    has_fire_escape_stair_and_lift: true,
    has_fire_command_centre_and_tower: false,
    has_refuge_areas: false,
    fire_turning_radius_m: 12.0,
    staircase_width_m: 1.5,
    has_dual_piping_plan: false,
    has_broadband_cti_duct: true,
    has_stp_and_swm_plan: false,
    has_solar_water_heating_and_bg: false,
    has_ecbc_certificate: false,
    connected_electrical_load_kw: 65.0,
    rwh_pit_volume_provided_cum: 20.0,
    rooftop_area_sqm: null,
    cool_roof_sri: 94,
    solar_reflectance: 0.74,
    thermal_emittance: 0.82,
    has_cool_roof_spec: true,
    has_shared_continuous_basement_across_owners: false,
    estimated_construction_cost_inr: 25000000.0,
    uploaded_documents: [
      'REGISTERED_SALE_DEED', 'LINK_DOCUMENTS', 'ENCUMBRANCE_CERTIFICATE',
      'SITE_PHOTOGRAPH', 'PROPERTY_TAX_RECEIPT', 'APPROVED_LAYOUT_COPY',
      'ARCHITECTURAL_PLAN_PDF', 'SINGLE_WINDOW_UNDERTAKINGS', 'SOIL_TEST_REPORT',
      'STRUCTURAL_DESIGN_CERT', 'CAR_INSURANCE_POLICY', 'BUILDER_LICENSE',
    ],
  },
  cross_doc: {},
  extracted_provenance: [],
  generate_ai_narrative: true,
};

const ROUTE_LABELS: Record<PortalRoute, string> = {
  HOME: 'Home',
  ABOUT: 'About MA&UD & NirmanSetu',
  DEPARTMENTS: 'Telangana Departments Directory',
  DEPARTMENT_DETAIL: 'Department Rules & Amendments',
  SERVICES: 'Citizen Online Services',
  UPLOAD: 'Pre-Submission Building Plan Verification',
  REPORT: 'Statutory Compliance Audit Report',
  OFFICER: 'Town Planning Officer Escalation Desk',
  NEWS: 'Daily Construction & G.O. News Feed',
  MAP_TELANGANA: 'Telangana District & Municipality GIS Map',
  MAP_LOCALITY: 'Local Site Constraints Map (GPS)',
  CONTACTS: 'Contacts & Citizen Helplines',
};

export function App() {
  const [route, setRoute] = useState<PortalRoute>('HOME');
  const [selectedDeptSlug, setSelectedDeptSlug] = useState<string | null>(null);
  const [draft, setDraft] = useState<any>(DEFAULT_DRAFT);
  const [provenance, setProvenance] = useState<ProvenanceField[]>([]);
  const [report, setReport] = useState<ComplianceReport | null>(null);
  const [auditing, setAuditing] = useState(false);
  const [chatOpen, setChatOpen] = useState(false);
  const [health, setHealth] = useState<any>(null);

  // GIGW Accessibility & Bilingual Header States
  const [fontScale, setFontScale] = useState<number>(100);
  const [highContrast, setHighContrast] = useState<boolean>(false);
  const [underlineLinks, setUnderlineLinks] = useState<boolean>(false);
  const [lang, setLang] = useState<'EN' | 'TE'>('EN');

  useEffect(() => {
    fetchHealth().then(setHealth).catch(() => null);
  }, []);

  useEffect(() => {
    document.documentElement.style.fontSize = `${fontScale}%`;
  }, [fontScale]);

  const handleNavigate = (next: PortalRoute) => {
    if (next === 'DEPARTMENTS') {
      setSelectedDeptSlug(null);
    }
    setRoute(next);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleOpenDepartment = (slug: string) => {
    setSelectedDeptSlug(slug);
    setRoute('DEPARTMENT_DETAIL');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleRunAudit = async () => {
    setAuditing(true);
    try {
      const rep = await evaluateCompliance({
        ...draft,
        extracted_provenance: provenance,
        generate_ai_narrative: true,
      });
      setReport(rep);
      setRoute('REPORT');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    } finally {
      setAuditing(false);
    }
  };

  const activeDeptName = selectedDeptSlug
    ? TELANGANA_DEPARTMENTS.find((d) => d.slug === selectedDeptSlug)?.name
    : null;

  return (
    <div
      className={`min-h-screen flex flex-col bg-ivory ${highContrast ? 'gigw-high-contrast' : ''} ${
        underlineLinks ? 'gigw-underline-links' : ''
      }`}
    >
      {/* Frozen GIGW Sticky Top Header */}
      <GovHeader
        route={route}
        onNavigate={handleNavigate}
        onOpenDepartment={handleOpenDepartment}
        hasReport={Boolean(report)}
        onOpenChat={() => setChatOpen(true)}
        fontScale={fontScale}
        onFontScaleChange={setFontScale}
        lang={lang}
        onLangChange={setLang}
      />

      {/* Floating Right-Edge GIGW Universal Accessibility Widget */}
      <AccessibilityWidget
        fontScale={fontScale}
        onFontScaleChange={setFontScale}
        highContrast={highContrast}
        onToggleHighContrast={() => setHighContrast((v) => !v)}
        underlineLinks={underlineLinks}
        onToggleUnderlineLinks={() => setUnderlineLinks((v) => !v)}
        onResetAll={() => {
          setFontScale(100);
          setHighContrast(false);
          setUnderlineLinks(false);
        }}
      />

      {/* Official Subpage Breadcrumb Bar */}
      {route !== 'HOME' && (
        <div className="bg-parchment border-b border-borderwarm">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 py-2.5 flex flex-wrap items-center justify-between gap-2 text-xs">
            <nav aria-label="Breadcrumb" className="flex items-center gap-1.5 text-muted font-medium">
              <button
                type="button"
                onClick={() => handleNavigate('HOME')}
                className="inline-flex items-center gap-1 text-civic-800 hover:text-amber-700 font-semibold"
              >
                <Home className="w-3.5 h-3.5" />
                Home
              </button>
              <ChevronRight className="w-3.5 h-3.5" />
              {(route === 'UPLOAD' ||
                route === 'REPORT' ||
                route === 'OFFICER' ||
                route === 'MAP_TELANGANA' ||
                route === 'MAP_LOCALITY') && (
                <>
                  <button
                    type="button"
                    onClick={() => handleNavigate('SERVICES')}
                    className="text-civic-800 hover:text-amber-700 font-semibold"
                  >
                    Services
                  </button>
                  <ChevronRight className="w-3.5 h-3.5" />
                </>
              )}
              {route === 'DEPARTMENT_DETAIL' && (
                <>
                  <button
                    type="button"
                    onClick={() => handleNavigate('DEPARTMENTS')}
                    className="text-civic-800 hover:text-amber-700 font-semibold"
                  >
                    Departments
                  </button>
                  <ChevronRight className="w-3.5 h-3.5" />
                </>
              )}
              <span className="font-bold text-ink">
                {route === 'DEPARTMENT_DETAIL' && activeDeptName ? activeDeptName : ROUTE_LABELS[route]}
              </span>
            </nav>

            <div className="flex items-center gap-2">
              {route === 'UPLOAD' && report && (
                <button
                  type="button"
                  onClick={() => handleNavigate('REPORT')}
                  className="text-xs font-bold text-emerald-800 hover:underline inline-flex items-center gap-1"
                >
                  <FileCheck2 className="w-3.5 h-3.5" />
                  View Latest Audit Report &rarr;
                </button>
              )}
              {route === 'REPORT' && (
                <button
                  type="button"
                  onClick={() => handleNavigate('UPLOAD')}
                  className="btn-outline-civic px-3 py-1 text-xs"
                >
                  &larr; Upload / Edit Documents
                </button>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Main Content Landmark */}
      <main id="main-content" className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-7">
        {route === 'HOME' && (
          <HomeView
            onNavigate={handleNavigate}
            onOpenDepartment={handleOpenDepartment}
            onOpenChat={() => setChatOpen(true)}
            lang={lang}
          />
        )}
        {route === 'ABOUT' && <AboutGovView onNavigate={handleNavigate} />}
        {(route === 'DEPARTMENTS' || route === 'DEPARTMENT_DETAIL') && (
          <DepartmentsView
            selectedSlug={route === 'DEPARTMENT_DETAIL' ? selectedDeptSlug : null}
            onSelectDepartment={(slug) => {
              if (slug) {
                handleOpenDepartment(slug);
              } else {
                handleNavigate('DEPARTMENTS');
              }
            }}
            onNavigate={handleNavigate}
          />
        )}
        {route === 'SERVICES' && (
          <ServicesHubView
            onNavigate={handleNavigate}
            onOpenChat={() => setChatOpen(true)}
            hasReport={Boolean(report)}
          />
        )}
        {route === 'UPLOAD' && (
          <UploadVerifyView
            draft={draft}
            setDraft={setDraft}
            provenance={provenance}
            setProvenance={setProvenance}
            onRunAudit={handleRunAudit}
            auditing={auditing}
          />
        )}
        {route === 'REPORT' && report && (
          <ReportView
            report={report}
            onOpenChat={() => setChatOpen(true)}
            onOpenOfficerDesk={() => handleNavigate('OFFICER')}
          />
        )}
        {route === 'OFFICER' && <OfficerDeskView />}
        {route === 'NEWS' && <NewsFeedView onNavigate={handleNavigate} />}
        {route === 'MAP_TELANGANA' && <TelanganaJurisdictionMapView />}
        {route === 'MAP_LOCALITY' && <LocalityConstraintMapView />}
        {route === 'CONTACTS' && <ContactsGovView />}
      </main>

      {/* Comprehensive 4-Column Telangana Government GIGW Footer */}
      <GovFooter
        onNavigate={handleNavigate}
        onOpenDepartment={handleOpenDepartment}
        health={health}
      />

      {/* Project-Isolated RAG AI Assistant Drawer */}
      <RagChatDrawer open={chatOpen} onClose={() => setChatOpen(false)} report={report} />
    </div>
  );
}

export default App;
