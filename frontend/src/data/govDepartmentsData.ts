import { GAZETTE_URL } from '../siteConfig';

export interface GovDepartmentInfo {
  slug: string;
  code: string;
  name: string;
  teluguName: string;
  group: 'Urban, Municipal & Land Administration' | 'NOC, Finance, Infrastructure & Allied Departments';
  ministryPortfolio: string;
  headquarters: string;
  helpline: string;
  officialPortalUrl: string;
  mandateSummary: string;
  roleInBuildingPermits: string;
  keyActsAndAmendments: {
    ref: string;
    year: string;
    summary: string;
  }[];
  citizenServices: string[];
}

export const TELANGANA_DEPARTMENTS: GovDepartmentInfo[] = [
  {
    slug: 'maud',
    code: 'MA&UD',
    name: 'Municipal Administration & Urban Development (MA&UD)',
    teluguName: 'పురపాలక పరిపాలన మరియు పట్టణాభివృద్ధి శాఖ',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Apex Policy & Statutory Rule-Making Department (G.O.Ms.No. 168 & G.O.Ms.No. 95)',
    headquarters: 'Dr. B.R. Ambedkar Telangana State Secretariat, Hyderabad - 500022',
    helpline: '040-23450076 / 1800-599-2266',
    officialPortalUrl: 'https://maud.telangana.gov.in/',
    mandateSummary:
      'The Municipal Administration & Urban Development Department is the apex administrative department of the Government of Telangana formulating statewide building rules, master plans, municipal governance laws, Transferable Development Rights (TDR) policy, and digital single-window platforms (TG-bPASS & BuildNow).',
    roleInBuildingPermits:
      'Notifies all Development Control Regulations (DCR), setback tables, road-widening concessions, stilt/podium norms, Cool Roof mandates, and high-rise scrutiny procedures across GHMC, CURE Corporations, HMDA, and 140+ Urban Local Bodies.',
    keyActsAndAmendments: [
      {
        ref: 'G.O.Ms.No. 95, MA&UD (Plg.III)',
        year: '2026',
        summary: 'Updated high-rise setback schedules, podium step-back rules, and mandatory 10%+ TDR floor bands above 10 floors.',
      },
      {
        ref: 'G.O.Ms.No. 55 & G.O.Ms.No. 264, MA&UD',
        year: '2026',
        summary: 'Core Urban Region (CURE) administrative reorganization across GHMC, Cyberabad (CMC), and Malkajgiri (MMC).',
      },
      {
        ref: 'G.O.Ms.No. 168, MA&UD',
        year: '2012',
        summary: 'Principal Telangana Building Rules governing plot setbacks, parking norms, 10% mortgage, and occupancy categories.',
      },
    ],
    citizenServices: [
      'Statewide Building & Layout Rules Gazette Notifications',
      'Digital TDR Bank & Utilization Oversight',
      'BuildNow / TG-bPASS Single-Window Governance',
      'Cool Roof & Green Building Policy Implementation',
    ],
  },
  {
    slug: 'ghmc-cure',
    code: 'GHMC / CURE',
    name: 'Greater Hyderabad, Cyberabad & Malkajgiri Municipal Corporations',
    teluguName: 'గ్రేటర్ హైదరాబాద్, సైబరాబాద్ & మల్కాజిగిరి మున్సిపల్ కార్పొరేషన్లు',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Urban Local Body Sanctioning Authorities (Core Urban Region Inside ORR)',
    headquarters: 'CC Complex, Tank Bund Road, Lower Tank Bund, Hyderabad - 500063',
    helpline: '040-21111111 / 155304',
    officialPortalUrl: 'https://www.ghmc.gov.in/',
    mandateSummary:
      'Governs civic administration, town planning scrutiny, road widening, property tax assessment, and Occupancy Certificate inspections across the Core Urban Region (GHMC Core, Cyberabad Municipal Corporation for western IT corridors, and Malkajgiri Municipal Corporation for northern/eastern zones).',
    roleInBuildingPermits:
      'Primary Municipal Sanctioning Authority for plots inside corporation limits—handling Instant Registration (≤200 sq.m), Self-Certification (200–500 sq.m), Single-Window Building Permits, 10% Mortgage Deed registration/release, and High-Rise Committee scrutiny.',
    keyActsAndAmendments: [
      {
        ref: 'GHMC Act, 1955 & Telangana Municipalities Act, 2019',
        year: '2019–2026',
        summary: 'Statutory time-bound 21-day single-window building permission & 15-day Occupancy Certificate mandate.',
      },
      {
        ref: 'Banjara Hills & Jubilee Hills Ward-8 Special Zoning',
        year: '2024–2026',
        summary: 'Special height and commercial corridor restrictions within designated residential pockets of Ward-8.',
      },
    ],
    citizenServices: [
      'Building Plan Sanction & Plinth Inspection',
      'Occupancy Certificate (OC) & 10% Mortgage Release',
      'Property Tax PTIN Assessment & Mutation',
      'Master Plan Road Widening & Digital TDR Issuance',
    ],
  },
  {
    slug: 'hmda',
    code: 'HMDA',
    name: 'Hyderabad Metropolitan Development Authority (HMDA)',
    teluguName: 'హైదరాబాద్ మెట్రోపాలిటన్ డెవలప్‌మెంట్ అథారిటీ',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Metropolitan Master Plan, ORR Growth Corridor & Layout Approvals',
    headquarters: 'Swarnajayanthi Complex, Sanjeeva Reddy Nagar, Ameerpet, Hyderabad - 500038',
    helpline: '040-27003313 / 1800-599-8888',
    officialPortalUrl: 'https://www.hmda.gov.in/',
    mandateSummary:
      'Plans and regulates balanced metropolitan development across 7,257 sq.km spanning 7 districts around Hyderabad, administering Master Plan 2031/2050 land-use zones, the 1 km Outer Ring Road Growth Corridor (ORRGC), and large multi-acre townships.',
    roleInBuildingPermits:
      'Issues Land-Use Information Certificates, sanctions layouts and high-rise developments in peri-urban mandals outside CURE corporations, enforces special ORRGC 1 km belt access/service-road rules (7m service road mandate), and collects Metropolitan Development Charges.',
    keyActsAndAmendments: [
      {
        ref: 'HMDA Act, 2008 & ORRGC Special Development Regulations',
        year: '2008–2026',
        summary: 'Mandates 7.0m wide service road or slip-road access and green buffer strips along the 1 km ORR Growth Corridor.',
      },
      {
        ref: 'Master Plan Land Use Zoning Regulations',
        year: '2025',
        summary: 'Defines R1–R4 Residential, Commercial, Manufacturing, Public/Semi-Public, Conservation, and Bio-Conservation zones.',
      },
    ],
    citizenServices: [
      'Master Plan Land-Use Certificate & Change of Land Use (CLU)',
      'Gated Community & Township Layout Approvals',
      'ORR Growth Corridor High-Rise Clearances',
      'Lake Protection Committee FTL Master Maps',
    ],
  },
  {
    slug: 'dtcp',
    code: 'DTCP',
    name: 'Directorate of Town and Country Planning (DTCP)',
    teluguName: 'టౌన్ అండ్ కంట్రీ ప్లానింగ్ డైరెక్టరేట్',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'District Municipalities, Urban Development Authorities & Gram Panchayat Technical Approvals',
    headquarters: '640, AC Guards, Masab Tank, Hyderabad - 500004',
    helpline: '040-23314622',
    officialPortalUrl: 'https://dtcp.telangana.gov.in/',
    mandateSummary:
      'Provides technical town-planning scrutiny across all municipalities, municipal corporations, and Urban Development Authorities outside HMDA, ensuring uniform layout standards, road hierarchies, and open-space reservations.',
    roleInBuildingPermits:
      'Accords technical layout patterns, LRS (Layout Regularization Scheme) scrutiny, industrial/institutional conversions, and multi-storeyed technical clearances in district ULBs via BuildNow / TG-bPASS.',
    keyActsAndAmendments: [
      {
        ref: 'Telangana Regularization of Unapproved Layouts Rules (LRS)',
        year: '2020–2026',
        summary: 'Governs regularization charges and 14% open-space pro-rata compounding for unapproved plots prior to cutoff dates.',
      },
    ],
    citizenServices: [
      'DTCP Layout Technical Approval',
      'LRS Plot Regularization Proceedings',
      'Master Plan Road Pattern Verification',
      'Licensed Technical Personnel (Architect/Engineer) Empanelment',
    ],
  },
  {
    slug: 'hydraa',
    code: 'HYDRAA',
    name: 'Hyderabad Disaster Response & Asset Protection Agency (HYDRAA)',
    teluguName: 'హైడ్రా — విపత్తుల స్పందన మరియు ప్రభుత్వ ఆస్తుల పరిరక్షణ సంస్థ',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Lake FTL, Buffer Zones, Storm-Water Nalas & Public Park Protection',
    headquarters: 'Buddha Bhavan Complex, Ranigunj, Secunderabad - 500003',
    helpline: '040-29560509 / 9000113667',
    officialPortalUrl: 'https://ghmc.gov.in/',
    mandateSummary:
      'Constituted under G.O.Ms.No. 99 (MA&UD) to safeguard lakes, Full Tank Level (FTL) boundaries, storm-water nalas, layout open spaces, and government land assets across the Telangana Core Urban Region up to the Outer Ring Road.',
    roleInBuildingPermits:
      'Audits zero-construction water-body buffers (30m for lakes ≥10 Ha, 9m for lakes <10 Ha and major nalas, 2m–3m for feeder channels) and flags constructions encroaching on preliminary or final notified FTL contours.',
    keyActsAndAmendments: [
      {
        ref: 'G.O.Ms.No. 99, MA&UD (HYDRAA Charter)',
        year: '2024–2026',
        summary: 'Establishes unified enforcement and GIS FTL verification across all water bodies inside the ORR region.',
      },
      {
        ref: 'G.O.Ms.No. 168 Rule 3(a) Water Body Buffer Schedule',
        year: '2012–2026',
        summary: 'Prohibits any permanent building activity inside prescribed FTL and recreational buffer strips.',
      },
    ],
    citizenServices: [
      'Notified Lake FTL & Buffer Distance Verification',
      'Encroachment Grievance Redressal',
      'Urban Flood & Storm-Water Nala Asset Protection',
    ],
  },
  {
    slug: 'rera',
    code: 'TG-RERA',
    name: 'Telangana Real Estate Regulatory Authority (TG-RERA)',
    teluguName: 'తెలంగాణ రియల్ ఎస్టేట్ రెగ్యులేటరీ అథారిటీ',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Real Estate Project Registration, Escrow Protection & Homebuyer Redressal',
    headquarters: 'DTCP Building, AC Guards, Masab Tank, Hyderabad - 500004',
    helpline: '040-29394972',
    officialPortalUrl: 'https://rera.telangana.gov.in/',
    mandateSummary:
      'Regulates real estate promotion and safeguards homebuyers across Telangana by mandating registration, 70% dedicated project escrow accounts, quarterly construction progress disclosures, and carpet-area transparency.',
    roleInBuildingPermits:
      'Mandatory post-sanction registration for every residential/commercial project where plot area exceeds 500 sq.m or total apartments exceed 8 units before any marketing, booking, or sale agreement.',
    keyActsAndAmendments: [
      {
        ref: 'Real Estate (Regulation and Development) Act, 2016 & TG-RERA Rules, 2017',
        year: '2017–2026',
        summary: 'Requires valid municipal building permit, approved plan PDF, title search report, and encumbrance disclosure.',
      },
    ],
    citizenServices: [
      'Registered Project & Promoter Verification',
      'Real Estate Agent Licensing',
      'Homebuyer Complaint & Adjudication Portal',
    ],
  },
  {
    slug: 'revenue',
    code: 'REVENUE',
    name: 'Revenue & Land Administration Department (Bhu Bharati)',
    teluguName: 'రెవెన్యూ మరియు భూ పరిపాలన శాఖ (భూ భారతి)',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Land Records, NALA Non-Agricultural Conversion & Section 22-A Clearance',
    headquarters: 'CCLA Office, Nampally Station Road, AnnapurnaBlock, Hyderabad - 500001',
    helpline: '1800-599-4788',
    officialPortalUrl: 'https://ccla.telangana.gov.in/',
    mandateSummary:
      'Maintains sovereign record-of-rights (RoR), village Pahani/Adangal records, Government/Assigned/Inam/Waqf/Endowment prohibited land lists, and agricultural-to-non-agricultural (NALA) land conversion proceedings.',
    roleInBuildingPermits:
      'Verifies clean title ownership, NALA conversion challan status, absence from Prohibited Property List (Sec. 22-A), and issues Joint Collector / Tahsildar Revenue NOC for plots abutting water bodies or government survey numbers.',
    keyActsAndAmendments: [
      {
        ref: 'Telangana Bhu Bharati (Record of Rights in Land) Act',
        year: '2024–2026',
        summary: 'Modernized survey-backed land title registry replacing legacy manual disputes with transparent appeal tribunals.',
      },
      {
        ref: 'Telangana NALA Act (Agricultural Land Conversion)',
        year: '2006–2026',
        summary: 'Mandates non-agricultural conversion tax clearance prior to municipal layout or building sanction.',
      },
    ],
    citizenServices: [
      'Land Record / Survey Number Search',
      'NALA Non-Agricultural Conversion Certificate',
      'Revenue NOC near Water Bodies & Government Lands',
    ],
  },
  {
    slug: 'igrs',
    code: 'IGRS',
    name: 'Registration and Stamps Department (IGRS Telangana)',
    teluguName: 'రిజిస్ట్రేషన్ మరియు స్టాంపుల శాఖ',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Registered Sale Deeds, Encumbrance Certificates (EC), Market Value & 10% Mortgage Deeds',
    headquarters: '5-3-953, Mojamjahi Market, Nizam Shahi Road, Hyderabad - 500001',
    helpline: '1800-599-4788',
    officialPortalUrl: 'https://registration.telangana.gov.in/',
    mandateSummary:
      'Administers property registration, stamp duty collection, Basic Market Value (unit rate) guidelines, Encumbrance Certificates, and registered municipal mortgage deeds across all Sub-Registrar Offices (SROs) in Telangana.',
    roleInBuildingPermits:
      'Supplies the Registered Sale Deed, Link Documents, 13-year Encumbrance Certificate (EC), and registers the mandatory 10% Built-Up Area Mortgage Deed in favor of the Municipal Commissioner before building permit release.',
    keyActsAndAmendments: [
      {
        ref: 'Registration Act, 1908 — Section 22-A & Digital Mortgage Integration',
        year: '2025–2026',
        summary: 'Enables slot-based SRO verification and automated 10% municipal mortgage reconveyance upon OC issuance.',
      },
    ],
    citizenServices: [
      'Online Encumbrance Certificate (EC) Search',
      'Locality Unit-Rate Market Value & Stamp Duty Calculator',
      'Certified Copy of Registered Sale Deed & 10% Mortgage Registration',
    ],
  },
  {
    slug: 'survey',
    code: 'SS&LR',
    name: 'Survey, Settlement and Land Records Department',
    teluguName: 'సర్వే, సెటిల్మెంట్ మరియు ల్యాండ్ రికార్డ్స్ శాఖ',
    group: 'Urban, Municipal & Land Administration',
    ministryPortfolio: 'Cadastral Tippons, Village Maps, FMB Sketches & Boundary Demarcation',
    headquarters: 'Narayanguda, Central Survey Office, Hyderabad - 500029',
    helpline: '040-27564702',
    officialPortalUrl: 'https://ccla.telangana.gov.in/',
    mandateSummary:
      'Custodian of village cadastral maps, Field Measurement Books (FMB), Tippons, Town Survey Land Records (TSLR) inside erstwhile MCH wards, and DGPS geodetic boundary demarcation.',
    roleInBuildingPermits:
      'Resolves boundary mismatches between Sale Deed area and physical site survey, provides TSLR extracts inside core Hyderabad wards, and certifies sub-division survey numbers.',
    keyActsAndAmendments: [
      {
        ref: 'Telangana Survey and Boundaries Act',
        year: '1923–2026',
        summary: 'Governs TSLR verification in core urban wards and licensed surveyor DGPS plot polygon coordinates.',
      },
    ],
    citizenServices: [
      'TSLR (Town Survey Land Record) Extract',
      'FMB / Tippon & Village Map Download',
      'Licensed Surveyor Plot Demarcation',
    ],
  },
  {
    slug: 'fire',
    code: 'TGFD',
    name: 'Telangana Fire, Disaster Response, Emergency & Civil Defence',
    teluguName: 'తెలంగాణ అగ్నిమాపక మరియు విపత్తు స్పందన శాఖ',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'Provisional & Final Multi-Storeyed Building (MSB) Fire NOC',
    headquarters: 'BRKR Bhavan, Tank Bund Road, Hyderabad - 500063',
    helpline: '101 / 040-23442944',
    officialPortalUrl: 'https://fire.telangana.gov.in/',
    mandateSummary:
      'Enforces National Building Code (NBC Part-4) life-safety norms, fire-tender access geometry, staircase pressurization, refuge areas, hydrant systems, and Provisional/Occupancy Fire NOCs across Telangana.',
    roleInBuildingPermits:
      'Mandatory Provisional Fire NOC for Residential Buildings >15m height (excl. stilt), Commercial/Institutional Buildings >18m height, and assembly/hazardous occupancies; verifies ≥6m fire driveway and ≥12m turning radius.',
    keyActsAndAmendments: [
      {
        ref: 'TGFD Circular Memo Rc.No. 3455/MSB/2026',
        year: '07-10-2026',
        summary: 'Harmonized 15m residential vs. 18m commercial Fire NOC triggers and fire command tower requirements above 30m.',
      },
    ],
    citizenServices: [
      'Online Provisional Fire NOC (Pre-Construction)',
      'Final Fire Occupancy Clearance Inspection',
      'NBC Part-4 High-Rise Fire Safety Audit',
    ],
  },
  {
    slug: 'finance',
    code: 'FINANCE',
    name: 'Finance & Planning Department',
    teluguName: 'ఆర్థిక మరియు ప్రణాళిక శాఖ',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'State Budget, IFMIS e-Challan Treasury, Municipal Grants & Urban Infrastructure Bonds',
    headquarters: 'Dr. B.R. Ambedkar Telangana State Secretariat, Hyderabad - 500022',
    helpline: '040-23452933',
    officialPortalUrl: 'https://finance.telangana.gov.in/',
    mandateSummary:
      'Manages state fiscal policy, IFMIS Cyber-Treasury collections, urban infrastructure capital outlays, SRDP/H-CITI flyover & corridor financing, and devolution of municipal development funds.',
    roleInBuildingPermits:
      'Processes statutory treasury remittances, Labour Cess (1% BOCW), Green Fund, and installment fee deferment schedules through integrated IFMIS / e-Pay gateways.',
    keyActsAndAmendments: [
      {
        ref: 'IFMIS Integrated Single-Window Challan Settlement Rules',
        year: '2025–2026',
        summary: 'Automates multi-department fee splitting across ULB, HMDA, Metro Water Board, and Labour Welfare Board.',
      },
    ],
    citizenServices: [
      'Cyber-Treasury e-Challan Verification',
      '1% Building & Other Construction Workers (BOCW) Cess Settlement',
      'Urban Infrastructure Capital Allocation Disclosures',
    ],
  },
  {
    slug: 'commercial-taxes',
    code: 'TAXES & REV',
    name: 'Commercial Taxes & Municipal Revenue Wing',
    teluguName: 'వాణిజ్య పన్నులు మరియు మున్సిపల్ రెవెన్యూ విభాగం',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'GST on Works Contracts, Vacant Land Tax (VLT), Property Tax & Trade Licensing',
    headquarters: 'CT Complex, Nampally, Hyderabad - 500001',
    helpline: '1800-425-3787',
    officialPortalUrl: 'https://www.tgct.gov.in/',
    mandateSummary:
      'Administers State GST compliance on construction contracts and coordinates municipal Vacant Land Tax (VLT) and Property Tax clearances required before building plan sanction.',
    roleInBuildingPermits:
      'Verifies up-to-date Vacant Land Tax (VLT) or existing Property Tax Receipt (zero-arrears certificate) during document completeness scrutiny and assigns post-OC PTIN assessments.',
    keyActsAndAmendments: [
      {
        ref: 'Telangana Municipalities VLT & Property Tax Assessment Rules',
        year: '2020–2026',
        summary: 'Links new Occupancy Certificates directly to automated GIS-measured Property Tax Identification Numbers.',
      },
    ],
    citizenServices: [
      'Vacant Land Tax (VLT) Calculation & Receipt',
      'Existing Structure Demolition / Tax No-Dues Certificate',
      'Commercial Occupancy & Trade License Integration',
    ],
  },
  {
    slug: 'irrigation',
    code: 'I&CAD',
    name: 'Irrigation & Command Area Development (I&CAD) Department',
    teluguName: 'నీటిపారుదల మరియు ఆయకట్టు అభివృద్ధి శాఖ',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'Hydrological Full Tank Level (FTL) Certification, Tanks, Canals & River Musi Buffers',
    headquarters: 'Jalasoudha Building, Erramanzil, Hyderabad - 500082',
    helpline: '040-23390794',
    officialPortalUrl: 'https://irrigation.telangana.gov.in/',
    mandateSummary:
      'Conducts hydraulic surveys, fixes Full Tank Level (FTL) and Maximum Water Level (MWL) weir coordinates for lakes/cheruvus across Telangana, and safeguards Musi River and irrigation canal corridors.',
    roleInBuildingPermits:
      'Jointly conducts field inspection with Revenue & Town Planning officers to issue Irrigation NOC whenever a proposed plot sits within 200m of a notified lake, cheruvu, shikham land, or major storm-water surplus course.',
    keyActsAndAmendments: [
      {
        ref: 'HMDA / I&CAD Notified Lakes FTL Directory & River Musi Buffer Norms',
        year: '2014–2026',
        summary: 'Establishes 50m river buffer outside municipal core and 30m/9m lake FTL buffer protections.',
      },
    ],
    citizenServices: [
      'Official Lake ID & FTL Contour Map Lookup',
      'Joint Irrigation & Revenue NOC for Abutting Plots',
      'Surplus Nala Diversion / Culvert Technical Clearance',
    ],
  },
  {
    slug: 'energy',
    code: 'ENERGY / TGREDCO',
    name: 'Energy Department (TGSPDCL & TGREDCO)',
    teluguName: 'విద్యుత్ శాఖ (టీజీఎస్పీడీసీఎల్ & టీజీరెడ్కో)',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'HT/LT Overhead Line Safety Clearance, Transformer Space, Rooftop Solar & EV Charging',
    headquarters: 'Vidyut Soudha, Khairatabad, Hyderabad - 500082',
    helpline: '1912 / 040-23431000',
    officialPortalUrl: 'https://tgsouthernpower.org/',
    mandateSummary:
      'Regulates urban electrical distribution (TGSPDCL), Energy Conservation Building Code (ECBC) compliance, Rooftop Solar PV net-metering, and public/residential EV charging infrastructure (TGREDCO).',
    roleInBuildingPermits:
      'Enforces horizontal/vertical safety clearances from 33kV/132kV/220kV EHT power lines, dedicated transformer yard allocation, ECBC compliance (connected load ≥100 kW), Rooftop Solar kWp norms, and EV charging bays.',
    keyActsAndAmendments: [
      {
        ref: 'G.O.Ms.No. 101 & 102 (Rooftop Solar PV & EV Charging Mandates) & Telangana ECBC Rules',
        year: '2026',
        summary: 'Mandates ≥5.0 kWp/1000 sq.m rooftop solar on plots ≥500 sq.m, ≥5% EV bays, and ECBC certificate for ≥100 kW commercial loads.',
      },
    ],
    citizenServices: [
      'EHT / HT Line Clearance Verification',
      'Telangana ECBC Compliance Certification',
      'Rooftop Solar Net-Metering & EV Load Sanction',
    ],
  },
  {
    slug: 'environment',
    code: 'EFS&T / TGPCB',
    name: 'Environment, Forests, Science & Technology (TGPCB & SEIAA)',
    teluguName: 'పర్యావరణ, అటవీ మరియు కాలుష్య నియంత్రణ మండలి',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'Environmental Clearance (BUA ≥ 20,000 sq.m), STP/SWM & Urban Forestry Tree Norms',
    headquarters: 'Paryavarana Bhavan, A-3, Industrial Estate, Sanathnagar, Hyderabad - 500018',
    helpline: '040-23887500',
    officialPortalUrl: 'https://tgpcb.cgg.gov.in/',
    mandateSummary:
      'Oversees State Environmental Impact Assessment (SEIAA) clearances for large construction projects, Consent for Establishment (CFE), Sewage Treatment Plants (STP), dual-piping treated water reuse, and construction dust control.',
    roleInBuildingPermits:
      'Mandatory SEIAA Environmental Clearance for projects with total Built-Up Area ≥20,000 sq.m, plus on-site STP, dual-piping plan, and Solid Waste Management provisioning for large residential/commercial complexes.',
    keyActsAndAmendments: [
      {
        ref: 'EIA Notification Item 8(a) & G.O.Ms.No. 168 Environmental Rules',
        year: '2006–2026',
        summary: 'Requires SEIAA EC above 20,000 sq.m BUA and mandatory STP + dual piping for apartment complexes above prescribed units.',
      },
    ],
    citizenServices: [
      'SEIAA Environmental Clearance (PARIVESH Link)',
      'TGPCB Consent for Establishment (CFE) & STP Audit',
      'Haritha Haram Mandatory Tree-Plantation Compliance',
    ],
  },
  {
    slug: 'roads-aviation',
    code: 'R&B / AAI',
    name: 'Roads & Buildings (R&B), Metro Rail & Airport Funnel Coordination',
    teluguName: 'రోడ్లు, భవనాలు, మెట్రో రైలు మరియు విమానాశ్రయ సమన్వయ విభాగం',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'State/National Highway Right-of-Way, Metro Viaduct Buffers & AAI CCZM Aviation Caps',
    headquarters: 'Erramanzil, R&B Headquarters, Hyderabad - 500082',
    helpline: '040-23391152',
    officialPortalUrl: 'https://roads.telangana.gov.in/',
    mandateSummary:
      'Safeguards Right-of-Way building lines along National/State Highways, HMRL Metro Rail viaduct safety zones, Defence (RCI/DRDL 1500m) security perimeters, and RGIA Shamshabad / Begumpet Airport Colour-Coded Zoning Map (CCZM) height funnels.',
    roleInBuildingPermits:
      'Requires AAI NOCAS Aviation NOC whenever site AMSL + building height breaches CCZM limits, HMRL NOC within Metro corridor influence zones, and Defence NOC inside the 1,500m RCI/DRDL/Cantonment buffer.',
    keyActsAndAmendments: [
      {
        ref: 'Ministry of Civil Aviation GSR 751(E) & Defence Works of Defence Act Restrictions',
        year: '2015–2026',
        summary: 'Enforces strict AMSL elevation limits and 1,500m DRDL/RCI security NOC / Officer escalation.',
      },
    ],
    citizenServices: [
      'AAI NOCAS Colour-Coded Elevation Verification',
      'Highway Right-of-Way & Access Permission',
      'Metro Rail Corridor Structural Proximity NOC',
    ],
  },
  {
    slug: 'education-health',
    code: 'EDU & INST',
    name: 'School/Higher Education & Institutional Infrastructure Wing',
    teluguName: 'విద్యా మరియు సంస్థాగత మౌలిక సదుపాయాల విభాగం',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'Educational Buildings, Hospitals, Auditorium Assembly Norms & Playground Standards',
    headquarters: 'Saifabad / Lakdikapul Education Directorate, Hyderabad - 500004',
    helpline: '040-23232349',
    officialPortalUrl: 'https://telangana.gov.in/',
    mandateSummary:
      'Sets safety, ventilation, staircase width, playground open-space, and fire-evacuation prerequisites for schools, colleges, coaching centers, hospitals, and public institutional buildings across Telangana.',
    roleInBuildingPermits:
      'Applies heightened institutional parking, wider corridor/staircase widths (≥1.50m–2.00m), accessible ramps/lifts, and mandatory Fire & Traffic Police NOCs for large institutional/assembly plots.',
    keyActsAndAmendments: [
      {
        ref: 'G.O.Ms.No. 168 Institutional & Assembly Building Provisions',
        year: '2012–2026',
        summary: 'Mandates dedicated drop-off bays, accessible barrier-free design, and enhanced fire-exit capacity.',
      },
    ],
    citizenServices: [
      'Educational Institution Building Safety Prerequisites',
      'Hospital & Healthcare Facility Structural/Fire Guidelines',
      'Barrier-Free Universal Accessibility Compliance',
    ],
  },
  {
    slug: 'itec',
    code: 'ITE&C',
    name: 'Information Technology, Electronics & Communications (ITE&C)',
    teluguName: 'ఇన్ఫర్మేషన్ టెక్నాలజీ, ఎలక్ట్రానిక్స్ & కమ్యూనికేషన్స్ శాఖ',
    group: 'NOC, Finance, Infrastructure & Allied Departments',
    ministryPortfolio: 'IT/ITES Tower Incentives, GRID Policy, CTI Fiber Ducting & AI e-Governance (BuildNow)',
    headquarters: 'D-Block, Dr. B.R. Ambedkar Telangana State Secretariat, Hyderabad - 500022',
    helpline: '040-23456401',
    officialPortalUrl: 'https://it.telangana.gov.in/',
    mandateSummary:
      'Drives Telangana Digital Governance, AI-powered public service delivery, Common Telecom Infrastructure (CTI) in-building fiber ducting standards, and Growth in Dispersion (GRID) IT/ITES office park incentives.',
    roleInBuildingPermits:
      'Mandates in-building Broadband / Common Telecom Infrastructure (CTI) fiber-ready ducting in multi-storeyed developments and coordinates special IT/ITES zoning and parking incentives.',
    keyActsAndAmendments: [
      {
        ref: 'CTI In-Building Telecom Ducting Mandate & Telangana AI Mission Governance',
        year: '2023–2026',
        summary: 'Requires pre-laid fiber optic CTI risers in apartment/commercial complexes prior to Occupancy Certificate.',
      },
    ],
    citizenServices: [
      'IT/ITES Park Single-Window Facilitation',
      'In-Building CTI Telecom Readiness Guidelines',
      'MeeSeva & T-App Folio Citizen Service Integration',
    ],
  },
];

export interface GovReferenceResource {
  title: string;
  category: string;
  authority: string;
  description: string;
  url: string;
  isInternalGazette?: boolean;
}

export const GOV_REFERENCE_RESOURCES: GovReferenceResource[] = [
  {
    title: 'Telangana MA&UD Official e-Gazette & GOIR Orders Repository',
    category: 'Gazette & G.O.s',
    authority: 'MA&UD Department',
    description: 'Download digitally signed G.O.Ms.No. 95, G.O.Ms.No. 101/102, and statutory DCR amendment notifications.',
    url: GAZETTE_URL,
    isInternalGazette: true,
  },
  {
    title: 'Telangana State Official Portal (telangana.gov.in)',
    category: 'State Gateway',
    authority: 'Government of Telangana',
    description: 'Central state directory for all 33 districts, secretariat departments, citizen schemes, and press releases.',
    url: 'https://www.telangana.gov.in/',
  },
  {
    title: 'TG-bPASS / BuildNow Unified Building Permission Portal',
    category: 'Building Permits',
    authority: 'MA&UD & ULBs',
    description: 'Official online portal for filing self-certification, single-window building permits, layout approvals, and OCs.',
    url: 'https://tgbpass.telangana.gov.in/',
  },
  {
    title: 'HMDA Master Plan 2031 / Cadastral & Village Land-Use Maps',
    category: 'Master Plans',
    authority: 'HMDA & DTCP',
    description: 'Inspect survey-wise residential, commercial, industrial, conservation, and water-body buffer zoning sheets.',
    url: 'https://www.hmda.gov.in/',
  },
  {
    title: 'IGRS Basic Market Value Rates, Stamp Duty & EC Search',
    category: 'Registration & Stamps',
    authority: 'IGRS Telangana',
    description: 'Check locality market value per sq.yd, verify 13-year Encumbrance Certificates, and inspect Section 22-A lists.',
    url: 'https://registration.telangana.gov.in/',
  },
  {
    title: 'TG-RERA Registered Real Estate Projects & Builders Directory',
    category: 'RERA Compliance',
    authority: 'TG-RERA',
    description: 'Verify RERA registration certificates, sanctioned floor counts, and quarterly escrow disclosures.',
    url: 'https://rera.telangana.gov.in/',
  },
];
