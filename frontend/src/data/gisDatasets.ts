export interface JurisdictionFeature {
  id: string;
  name: string;
  level: 'DISTRICT' | 'CORPORATION' | 'WATER_BODY';
  color: string;
  coords: [number, number][];
  authority: string;
  masterPlan: string;
  areaLabel: string;
  bufferLimit?: string;
  rules: string[];
  governingGO: string;
}

export const TELANGANA_DISTRICTS: JurisdictionFeature[] = [
  {
    id: 'dist-hyd',
    name: 'Hyderabad District',
    level: 'DISTRICT',
    color: '#047857',
    coords: [
      [17.48, 78.37],
      [17.49, 78.52],
      [17.34, 78.54],
      [17.32, 78.41],
      [17.40, 78.36],
    ],
    authority: 'GHMC / Cyberabad MC / Malkajgiri MC (Zoom in to view CURE divisions)',
    masterPlan: 'MDP-2031 / Core Urban Region Plan',
    areaLabel: '217 sq.km',
    rules: [
      'Inside ORR Core Urban Region (CURE) governed by G.O.Ms.No. 55 & 264 (2026).',
      'Buildings ≤ 10 floors sanctioned by respective Municipal Commissioner.',
      'Buildings > 10 floors routed to HMDA/GHMC MSB High-Rise Committee.',
    ],
    governingGO: 'G.O.Ms.No. 55 & 45 / 2026',
  },
  {
    id: 'dist-rr',
    name: 'Rangareddy District',
    level: 'DISTRICT',
    color: '#0F766E',
    coords: [
      [17.48, 78.10],
      [17.48, 78.38],
      [17.32, 78.41],
      [17.33, 78.60],
      [17.12, 78.68],
      [17.02, 78.25],
      [17.24, 78.00],
    ],
    authority: 'Cyberabad MC / HMDA / DTCP / Shamshabad ULBs',
    masterPlan: 'HMDA MDP-2031 & GO-111 Bio-Conservation Zones',
    areaLabel: '5,031 sq.km',
    rules: [
      'Includes IT Corridor (Gachibowli, Kokapet, Raidurg) & RGIA Shamshabad Aviation Zone.',
      'Bio-Conservation Zone (G.O.111 villages like Janwada) enforces strict low-density caps.',
      'RCI-DRDL Balapur 1,500m perimeter enforces mandatory defence height restrictions.',
    ],
    governingGO: 'G.O.Ms.No. 168, G.O.111 & G.O.95/2026',
  },
  {
    id: 'dist-medchal',
    name: 'Medchal-Malkajgiri District',
    level: 'DISTRICT',
    color: '#D97706',
    coords: [
      [17.68, 78.35],
      [17.68, 78.72],
      [17.35, 78.69],
      [17.35, 78.52],
      [17.48, 78.37],
    ],
    authority: 'Malkajgiri MC (MMC) / HMDA / Medchal ULBs',
    masterPlan: 'HMDA Master Plan 2031 (North & East Urban Corridor)',
    areaLabel: '1,084 sq.km',
    rules: [
      'Covers Uppal, Malkajgiri, Kompally, LB Nagar border, and Medchal industrial corridors.',
      'Hakimpet Air Force Station funnel imposes strict aviation height NOCs.',
      ' plots ≤ 200 sq.m & ≤ 10m qualify for BuildNow Instant Registration.',
    ],
    governingGO: 'G.O.Ms.No. 264/2026 & GSR 751(E)',
  },
  {
    id: 'dist-sangareddy',
    name: 'Sangareddy District',
    level: 'DISTRICT',
    color: '#4F46E5',
    coords: [
      [17.98, 77.65],
      [17.95, 78.34],
      [17.48, 78.36],
      [17.48, 78.00],
      [17.68, 77.58],
    ],
    authority: 'HMDA (West Zone) / DTCP / Sangareddy Municipality',
    masterPlan: 'HMDA Western Growth Corridor & Industrial Zones',
    areaLabel: '4,403 sq.km',
    rules: [
      'Ameenpur & Patancheru lake chains protected under strict 30m FTL buffers.',
      'Manufacturing/Industrial Zone allows Dormitories/Hostels under G.O.148/2024.',
    ],
    governingGO: 'G.O.Ms.No. 33/2013 & G.O.148/2024',
  },
  {
    id: 'dist-warangal',
    name: 'Hanumakonda / Warangal District',
    level: 'DISTRICT',
    color: '#0369A1',
    coords: [
      [18.25, 79.35],
      [18.22, 79.88],
      [17.82, 79.92],
      [17.78, 79.38],
    ],
    authority: 'GWMC (Greater Warangal Municipal Corp) & KUDA',
    masterPlan: 'KUDA Master Plan 2041',
    areaLabel: '2,175 sq.km',
    rules: [
      'Heritage monument buffer zones near Warangal Fort & Thousand Pillar Temple (NMA NOC).',
      'Standard Telangana Building Rules (G.O.168/2012 & BuildNow) apply.',
    ],
    governingGO: 'Telangana Municipalities Act 2019 & G.O.168',
  },
  {
    id: 'dist-karimnagar',
    name: 'Karimnagar District',
    level: 'DISTRICT',
    color: '#7C3AED',
    coords: [
      [18.72, 78.90],
      [18.68, 79.42],
      [18.26, 79.42],
      [18.28, 78.88],
    ],
    authority: 'Karimnagar Municipal Corporation & DTCP',
    masterPlan: 'Karimnagar Smart City & Urban Master Plan',
    areaLabel: '2,128 sq.km',
    rules: [
      'Lower Manair Dam reservoir boundary enforces hydrological buffer clearance.',
      'Self-certification permitted for residential plots 200–500 sq.m up to 10m.',
    ],
    governingGO: 'G.O.Ms.No. 168/2012 & Sec. 174 Municipalities Act',
  },
  {
    id: 'dist-nizamabad',
    name: 'Nizamabad District',
    level: 'DISTRICT',
    color: '#BE123C',
    coords: [
      [18.96, 77.75],
      [18.92, 78.42],
      [18.45, 78.45],
      [18.48, 77.75],
    ],
    authority: 'Nizamabad Municipal Corporation & DTCP',
    masterPlan: 'Nizamabad District Urban Master Plan',
    areaLabel: '4,288 sq.km',
    rules: [
      'DTCP layout approval and LRS verification mandatory for unapproved layouts post-2020.',
    ],
    governingGO: 'G.O.Ms.No. 168/2012 & LRS Rules',
  },
  {
    id: 'dist-khammam',
    name: 'Khammam District',
    level: 'DISTRICT',
    color: '#0D9488',
    coords: [
      [17.65, 80.02],
      [17.58, 80.72],
      [16.95, 80.65],
      [17.02, 79.98],
    ],
    authority: 'Khammam Municipal Corporation & SUDA',
    masterPlan: 'Stambhadri Urban Development Authority (SUDA) Plan',
    areaLabel: '4,361 sq.km',
    rules: [
      'Munneru river flood-line buffer restrictions apply along low-lying municipal wards.',
    ],
    governingGO: 'G.O.Ms.No. 168/2012 & River Buffer Rules',
  },
  {
    id: 'dist-nalgonda',
    name: 'Nalgonda & Yadadri Belt',
    level: 'DISTRICT',
    color: '#B45309',
    coords: [
      [17.62, 78.75],
      [17.55, 79.58],
      [16.65, 79.62],
      [16.68, 78.72],
    ],
    authority: 'Nalgonda Municipality / YTDA / HMDA East Fringe',
    masterPlan: 'YTDA & Regional Ring Road (RRR) Growth Plan',
    areaLabel: '7,122 sq.km',
    rules: [
      'Special temple precinct regulations apply under Yadagirigutta Temple Development Authority (YTDA).',
    ],
    governingGO: 'YTDA Regulations & G.O.168/2012',
  },
  {
    id: 'dist-mahbubnagar',
    name: 'Mahabubnagar District',
    level: 'DISTRICT',
    color: '#4338CA',
    coords: [
      [17.05, 77.65],
      [17.02, 78.42],
      [16.45, 78.40],
      [16.48, 77.60],
    ],
    authority: 'Mahabubnagar Municipality / MUDA / DTCP',
    masterPlan: 'MUDA Master Plan & NH-44 Corridor Norms',
    areaLabel: '5,285 sq.km',
    rules: [
      'Highway Right-of-Way (RoW) setbacks mandatory along NH-44 abutting plots.',
    ],
    governingGO: 'G.O.Ms.No. 168/2012 & NHAI Access Rules',
  },
  {
    id: 'dist-adilabad',
    name: 'Adilabad & Northern Telangana',
    level: 'DISTRICT',
    color: '#15803D',
    coords: [
      [19.82, 78.30],
      [19.75, 79.48],
      [19.12, 79.42],
      [19.15, 78.25],
    ],
    authority: 'Adilabad Municipality / DTCP / Tribal Eco-Zones',
    masterPlan: 'District Town Planning & Forest Eco-Sensitive Buffers',
    areaLabel: '4,153 sq.km',
    rules: [
      'Eco-sensitive forest buffer clearance required adjoining Kawal Tiger Reserve boundaries.',
    ],
    governingGO: 'Forest Conservation Act & G.O.168/2012',
  },
];

// Zoom-Aware Hyderabad Metropolitan Municipal Corporations (Revealed Clearly When Zooming into Hyderabad!)
export const HYDERABAD_CORPORATIONS: JurisdictionFeature[] = [
  {
    id: 'corp-ghmc',
    name: 'GHMC Core Municipal Corporation',
    level: 'CORPORATION',
    color: '#047857',
    coords: [
      [17.465, 78.425],
      [17.462, 78.515],
      [17.405, 78.528],
      [17.342, 78.508],
      [17.335, 78.435],
      [17.392, 78.405],
    ],
    authority: 'Commissioner, Greater Hyderabad Municipal Corporation (GHMC)',
    masterPlan: 'Erstwhile MCH Core + Central Hyderabad Wards',
    areaLabel: '~260 sq.km',
    rules: [
      '≤ 10 Floors: GHMC Zonal ACP / Chief City Planner (G.O.Ms.No. 45/2026).',
      '> 10 Floors: HMDA/GHMC MSB Committee with revenue sharing.',
      'Banjara Hills / Jubilee Hills Ward-8 enforces special 15m height cap inside residential pockets.',
      'Heritage Precincts (Charminar, Golconda) require NMA / Heritage NOC.',
    ],
    governingGO: 'G.O.Ms.No. 55/2026, G.O.168 & G.O.95/2026',
  },
  {
    id: 'corp-cmc',
    name: 'Cyberabad Municipal Corporation (CMC)',
    level: 'CORPORATION',
    color: '#2563EB',
    coords: [
      [17.520, 78.315],
      [17.515, 78.430],
      [17.410, 78.422],
      [17.375, 78.365],
      [17.395, 78.300],
      [17.465, 78.295],
    ],
    authority: 'Commissioner, Cyberabad Municipal Corporation (CMC)',
    masterPlan: 'Western IT Corridor — Serilingampally, Madhapur, Gachibowli, Kondapur, Kukatpally',
    areaLabel: '~235 sq.km',
    rules: [
      'Covers Financial District, Nanakramguda, Gachibowli, Madhapur, Raidurg, Kondapur & Kukatpally.',
      'Mandatory 10%+ TDR utilization slabs apply above 10 floors (G.O.Ms.No. 95/2026).',
      'Mandatory Rooftop Solar PV (≥ 5 kWp/1000 sq.m BUA) & EV bays (≥ 5%) for large developments.',
      'Lakes like Durgam Cheruvu & Khajaguda require strict 30m/9m HYDRAA FTL buffers.',
    ],
    governingGO: 'G.O.Ms.No. 55/2026, G.O.95/2026 & G.O.101/102',
  },
  {
    id: 'corp-mmc',
    name: 'Malkajgiri Municipal Corporation (MMC)',
    level: 'CORPORATION',
    color: '#D97706',
    coords: [
      [17.560, 78.455],
      [17.552, 78.605],
      [17.415, 78.618],
      [17.318, 78.595],
      [17.315, 78.508],
      [17.405, 78.528],
      [17.462, 78.515],
    ],
    authority: 'Commissioner, Malkajgiri Municipal Corporation (MMC)',
    masterPlan: 'North & East Corridor — Malkajgiri, Uppal, L.B. Nagar, Saroornagar, Kompally',
    areaLabel: '~280 sq.km',
    rules: [
      'Covers Uppal, L.B. Nagar, Mansoorabad, Saroornagar, Malkajgiri, Alwal & Kompally.',
      'Post-2020 unapproved layouts without LRS/HMDA approval face hard rejection.',
      'Saroornagar Lake & Kapra Lake enforce 30m FTL buffer prohibitions.',
      'Hakimpet Airport Funnel impacts upper northern zones.',
    ],
    governingGO: 'G.O.Ms.No. 264/2026 & LRS Regularization Rules',
  },
  {
    id: 'corp-hmda',
    name: 'HMDA Peri-Urban & ORR Growth Corridor',
    level: 'CORPORATION',
    color: '#7C3AED',
    coords: [
      [17.590, 78.210],
      [17.615, 78.650],
      [17.240, 78.660],
      [17.215, 78.230],
      [17.390, 78.180],
    ],
    authority: 'Metropolitan Commissioner, HMDA (7,257 sq.km Region)',
    masterPlan: 'ORR 1 km Growth Corridor (ORRGC) & Peri-Urban Mandals',
    areaLabel: 'Outer Ring Road Belt',
    rules: [
      'Direct plot access onto ORR is strictly prohibited — minimum 7.0m service road mandatory.',
      'New polluting industries banned inside the 1 km ORRGC belt (G.O.470/2008).',
      'RGIA Shamshabad CCZM Aviation Height NOC required inside southern airport funnel.',
    ],
    governingGO: 'HMDA Act 2008 & G.O.Ms.No. 470/2008',
  },
];

export const HYDERABAD_MAJOR_WATER_BODIES: JurisdictionFeature[] = [
  {
    id: 'wb-hussain',
    name: 'Hussain Sagar Lake (FTL + 30m Buffer)',
    level: 'WATER_BODY',
    color: '#0284C7',
    coords: [
      [17.434, 78.463],
      [17.436, 78.481],
      [17.413, 78.484],
      [17.411, 78.465],
    ],
    authority: 'HYDRAA & Irrigation (I&CAD) Department',
    masterPlan: 'Notified Major Water Body (> 10 Ha)',
    areaLabel: '5.7 sq.km (570 Ha)',
    bufferLimit: '30 m Zero-Construction Buffer from FTL',
    rules: [
      'ZERO permanent structures allowed inside Full Tank Level (FTL) or 30m buffer strip.',
      'Joint Revenue, Irrigation & HYDRAA verification required for adjoining survey numbers.',
    ],
    governingGO: 'G.O.Ms.No. 99 (HYDRAA) & G.O.168 Rule 3(a)',
  },
  {
    id: 'wb-durgam',
    name: 'Durgam Cheruvu (Secret Lake FTL + 30m)',
    level: 'WATER_BODY',
    color: '#0284C7',
    coords: [
      [17.437, 78.384],
      [17.436, 78.396],
      [17.424, 78.395],
      [17.426, 78.383],
    ],
    authority: 'HYDRAA & Cyberabad Municipal Corp',
    masterPlan: 'Notified IT Corridor Lake (> 10 Ha)',
    areaLabel: '0.33 sq.km (33 Ha)',
    bufferLimit: '30 m Zero-Construction Buffer from FTL',
    rules: [
      'Strict 30m no-development buffer from certified FTL contour.',
      'Mandatory STP zero-discharge policy on surrounding high-rise IT & apartment towers.',
    ],
    governingGO: 'G.O.Ms.No. 99 (HYDRAA) & G.O.168 Rule 3(a)',
  },
  {
    id: 'wb-saroor',
    name: 'Saroornagar Lake (FTL + 30m Buffer)',
    level: 'WATER_BODY',
    color: '#0284C7',
    coords: [
      [17.358, 78.523],
      [17.358, 78.535],
      [17.347, 78.534],
      [17.348, 78.522],
    ],
    authority: 'HYDRAA & Malkajgiri Municipal Corp',
    masterPlan: 'Notified Urban Lake (> 10 Ha) near L.B. Nagar',
    areaLabel: '0.40 sq.km (40 Ha)',
    bufferLimit: '30 m Zero-Construction Buffer from FTL',
    rules: [
      'No residential or commercial construction allowed within 30m of lake FTL.',
      'Plots within 200m must obtain Irrigation & Revenue FTL NOC prior to sanction.',
    ],
    governingGO: 'G.O.Ms.No. 99 (HYDRAA) & G.O.168 Rule 3(a)',
  },
  {
    id: 'wb-osman',
    name: 'Osman Sagar Reservoir (G.O.111 Protected)',
    level: 'WATER_BODY',
    color: '#0369A1',
    coords: [
      [17.400, 78.260],
      [17.405, 78.318],
      [17.362, 78.315],
      [17.360, 78.255],
    ],
    authority: 'HMWSSB, HMDA & HYDRAA',
    masterPlan: 'Drinking Water Catchment — G.O.Ms.No. 111',
    areaLabel: '22 sq.km',
    bufferLimit: '30 m FTL + G.O.111 10 km Catchment Rule',
    rules: [
      'Polluting industries, massive commercial resorts & dense townships prohibited in catchment.',
      'Plots inside G.O.111 bio-conservation belt restricted to 10% coverage low-density norms.',
    ],
    governingGO: 'G.O.Ms.No. 111 (1996) & G.O.Ms.No. 99',
  },
  {
    id: 'wb-himayat',
    name: 'Himayat Sagar Reservoir (G.O.111 Protected)',
    level: 'WATER_BODY',
    color: '#0369A1',
    coords: [
      [17.345, 78.320],
      [17.348, 78.375],
      [17.305, 78.372],
      [17.302, 78.315],
    ],
    authority: 'HMWSSB, HMDA & HYDRAA',
    masterPlan: 'Drinking Water Catchment — G.O.Ms.No. 111',
    areaLabel: '21 sq.km',
    bufferLimit: '30 m FTL + G.O.111 Protected Catchment',
    rules: [
      'Strict environmental protection for drinking water catchment security.',
      'Requires prior HMDA & Irrigation NOC for any low-density agricultural-linked structure.',
    ],
    governingGO: 'G.O.Ms.No. 111 (1996) & G.O.Ms.No. 99',
  },
];

// =============================================================================
// SERVICE 04: LOCALITY CONSTRAINT & SITE EXPLORER (L.B. Nagar Default + Presets)
// =============================================================================
export interface LocalityConstraintFeature {
  id: string;
  type: 'WATER_BODY' | 'MAJOR_ROAD' | 'MALL_COMMERCIAL';
  name: string;
  areaOrWidth: string;
  bufferRule: string;
  restrictionLevel: 'HIGH — NO BUILD ZONE' | 'RESTRICTED SETBACK / NOC' | 'COMMERCIAL BUFFER / TRAFFIC NOC';
  geometryKind: 'polygon' | 'polyline' | 'circle';
  coords: [number, number][] | [number, number];
  radiusM?: number;
  rules: string[];
  governingGO: string;
}

export interface LocalityPreset {
  id: string;
  name: string;
  corporation: string;
  center: [number, number];
  zoom: number;
  features: LocalityConstraintFeature[];
}

export const LOCALITY_CONSTRAINT_PRESETS: LocalityPreset[] = [
  {
    id: 'lb-nagar',
    name: 'L.B. Nagar & Saroornagar',
    corporation: 'Malkajgiri Municipal Corporation (MMC)',
    center: [17.3485, 78.5450],
    zoom: 14,
    features: [
      {
        id: 'lbn-wb-1',
        type: 'WATER_BODY',
        name: 'Saroornagar Lake (FTL Boundary)',
        areaOrWidth: '40.0 Hectares (Approx. 99 Acres)',
        bufferRule: '30.0 m Strict Zero-Construction Buffer',
        restrictionLevel: 'HIGH — NO BUILD ZONE',
        geometryKind: 'polygon',
        coords: [
          [17.3585, 78.5235],
          [17.3582, 78.5345],
          [17.3478, 78.5340],
          [17.3482, 78.5225],
        ],
        rules: [
          'Do NOT purchase or construct any structure inside the shaded blue FTL boundary or 30m buffer ring.',
          'Lakes ≥ 10 Ha carry a mandatory 30m no-development buffer under G.O.Ms.No. 168 Rule 3(a) & G.O.99 (HYDRAA).',
          'Plots within 200m of FTL must enclose joint Irrigation + Revenue NOC prior to building permit.',
        ],
        governingGO: 'G.O.Ms.No. 99 (HYDRAA) & G.O.168 Rule 3(a)',
      },
      {
        id: 'lbn-wb-2',
        type: 'WATER_BODY',
        name: 'Mansoorabad Feeder Nala / Kunta',
        areaOrWidth: '3.8 Hectares (< 10 Ha)',
        bufferRule: '9.0 m Mandatory Buffer from Edge',
        restrictionLevel: 'HIGH — NO BUILD ZONE',
        geometryKind: 'circle',
        coords: [17.3435, 78.5620],
        radiusM: 185,
        rules: [
          'Water bodies below 10 Ha and major storm-water nalas mandate a 9m clear zero-construction buffer.',
          'No compound wall, ramp, or cellar excavation may encroach into the drainage corridor.',
        ],
        governingGO: 'G.O.Ms.No. 168 Rule 3(a)',
      },
      {
        id: 'lbn-rd-1',
        type: 'MAJOR_ROAD',
        name: 'NH-65 (Vijayawada Highway / L.B. Nagar Main Rd)',
        areaOrWidth: '60.0 m (200 ft) Proposed Master Plan RoW',
        bufferRule: 'Highway Building Line + Free Road-Widening Surrender',
        restrictionLevel: 'RESTRICTED SETBACK / NOC',
        geometryKind: 'polyline',
        coords: [
          [17.3670, 78.5150],
          [17.3490, 78.5450],
          [17.3380, 78.5690],
          [17.3260, 78.5950],
        ],
        rules: [
          'Abutting plots must surrender affected front strip free-of-cost for Master Plan road widening to unlock 4× TDR / height benefits.',
          'Direct vehicular ingress/egress for big hotels, malls & residential high-rises requires Traffic Police NOC & deceleration slip lane.',
          'No commercial hoarding or permanent ramp may occupy the mandatory front setback / utility corridor.',
        ],
        governingGO: 'G.O.Ms.No. 168 Rule 16 & NHAI Access Guidelines',
      },
      {
        id: 'lbn-rd-2',
        type: 'MAJOR_ROAD',
        name: 'Inner Ring Road (Uppal — L.B. Nagar — Sagar Rd)',
        areaOrWidth: '45.0 m (150 ft) Arterial Corridor',
        bufferRule: 'Minimum 5.0m–7.0m Front Setback + Traffic NOC',
        restrictionLevel: 'RESTRICTED SETBACK / NOC',
        geometryKind: 'polyline',
        coords: [
          [17.3750, 78.5565],
          [17.3490, 78.5450],
          [17.3230, 78.5425],
        ],
        rules: [
          'Commercial/Hotel complexes above 15m height require Provisional Fire NOC & Traffic Impact Assessment.',
          'Heavy vehicle entry restrictions apply during peak hours; dedicated visitor parking (10%) mandatory inside plot.',
        ],
        governingGO: 'MDP-2031 Arterial Road Norms & G.O.95/2026',
      },
      {
        id: 'lbn-mall-1',
        type: 'MALL_COMMERCIAL',
        name: 'DSL Virtue / L.B. Nagar Metro Commercial Hub',
        areaOrWidth: 'Major Commercial Mall & Metro Influence Zone',
        bufferRule: 'Metro Viaduct Clearance + Commercial Encroachment Guard',
        restrictionLevel: 'COMMERCIAL BUFFER / TRAFFIC NOC',
        geometryKind: 'circle',
        coords: [17.3492, 78.5495],
        radiusM: 210,
        rules: [
          'Residential housing directly abutting high-footfall malls must maintain acoustic/ventilation setbacks and avoid encroaching into mall fire-tender lanes.',
          'Properties within HMRL Metro Rail corridor require HMRL Structural Proximity NOC before deep cellar excavation.',
          'Mandatory 33%–44% commercial parking ratio applies to mixed-use/retail redevelopments.',
        ],
        governingGO: 'HMRL Corridor Norms & G.O.Ms.No. 168 Parking Table',
      },
      {
        id: 'lbn-mall-2',
        type: 'MALL_COMMERCIAL',
        name: 'Kothapet / Nagole Retail & Market Complex Zone',
        areaOrWidth: 'High-Density Retail Cluster',
        bufferRule: 'Mandatory Commercial Loading Bay & Anti-Encroachment Rule',
        restrictionLevel: 'COMMERCIAL BUFFER / TRAFFIC NOC',
        geometryKind: 'circle',
        coords: [17.3655, 78.5440],
        radiusM: 170,
        rules: [
          'Zero street-parking reliance allowed: full parking demand must be met on-plot via stilt/cellar/podium.',
          'Strictly prohibited to convert sanctioned residential plots into malls without formal CLU & Traffic NOC.',
        ],
        governingGO: 'G.O.Ms.No. 102/2021 & G.O.168',
      },
    ],
  },
  {
    id: 'gachibowli',
    name: 'Gachibowli & Financial District',
    corporation: 'Cyberabad Municipal Corporation (CMC)',
    center: [17.4320, 78.3480],
    zoom: 14,
    features: [
      {
        id: 'gcb-wb-1',
        type: 'WATER_BODY',
        name: 'Khajaguda / Malkam Cheruvu FTL Buffer',
        areaOrWidth: '18.5 Hectares',
        bufferRule: '30.0 m Zero-Construction Buffer from FTL',
        restrictionLevel: 'HIGH — NO BUILD ZONE',
        geometryKind: 'circle',
        coords: [17.4195, 78.3685],
        radiusM: 290,
        rules: [
          'Strict HYDRAA 30m FTL buffer applies; zero permanent construction allowed inside the boundary.',
          'Mandatory joint Revenue + Irrigation NOC for all surrounding IT/residential parcels.',
        ],
        governingGO: 'G.O.Ms.No. 99 (HYDRAA)',
      },
      {
        id: 'gcb-rd-1',
        type: 'MAJOR_ROAD',
        name: 'Outer Ring Road (ORR) & 1 km Growth Corridor',
        areaOrWidth: '150.0 m Expressway RoW + 7.0 m Service Road',
        bufferRule: 'No Direct Access — 7.0m Service Road Mandatory',
        restrictionLevel: 'RESTRICTED SETBACK / NOC',
        geometryKind: 'polyline',
        coords: [
          [17.4580, 78.3320],
          [17.4350, 78.3390],
          [17.4100, 78.3470],
        ],
        rules: [
          'Direct vehicular access onto ORR is strictly prohibited; minimum 7.0m paved service road is mandatory.',
          'New polluting industries prohibited inside the 1 km ORRGC belt (G.O.470/2008).',
        ],
        governingGO: 'G.O.Ms.No. 470/2008 (ORRGC)',
      },
      {
        id: 'gcb-mall-1',
        type: 'MALL_COMMERCIAL',
        name: 'Sarath City / Gachibowli IT & Mall Corridor',
        areaOrWidth: 'High-Rise Retail & IT Hub',
        bufferRule: 'Mandatory 10%+ TDR (>10 Flr) & Traffic NOC',
        restrictionLevel: 'COMMERCIAL BUFFER / TRAFFIC NOC',
        geometryKind: 'circle',
        coords: [17.4520, 78.3620],
        radiusM: 220,
        rules: [
          'High-rises exceeding 10 floors must utilize mandatory digital TDR slabs under G.O.Ms.No. 95/2026.',
          'Mandatory EV charging bays (≥5%) and rooftop solar PV (≥5 kWp/1000 sq.m) enforced.',
        ],
        governingGO: 'G.O.Ms.No. 95, 101 & 102 / 2026',
      },
    ],
  },
  {
    id: 'madhapur',
    name: 'Madhapur & HITEC City',
    corporation: 'Cyberabad Municipal Corporation (CMC)',
    center: [17.4415, 78.3875],
    zoom: 14,
    features: [
      {
        id: 'mdp-wb-1',
        type: 'WATER_BODY',
        name: 'Durgam Cheruvu Lake (FTL + 30m Buffer)',
        areaOrWidth: '33.0 Hectares',
        bufferRule: '30.0 m Strict Zero-Construction Buffer',
        restrictionLevel: 'HIGH — NO BUILD ZONE',
        geometryKind: 'polygon',
        coords: [
          [17.4368, 78.3845],
          [17.4360, 78.3955],
          [17.4250, 78.3948],
          [17.4260, 78.3832],
        ],
        rules: [
          'Strict zero-construction 30m FTL buffer under HYDRAA & Irrigation supervision.',
          'All adjoining developments require dual-piping & zero-discharge STP treatment plants.',
        ],
        governingGO: 'G.O.Ms.No. 99 (HYDRAA)',
      },
      {
        id: 'mdp-rd-1',
        type: 'MAJOR_ROAD',
        name: 'HITEC City — Madhapur Main Road (30m–45m)',
        areaOrWidth: '36.0 m Urban Arterial Road',
        bufferRule: 'Traffic Police NOC & Setback Protection',
        restrictionLevel: 'RESTRICTED SETBACK / NOC',
        geometryKind: 'polyline',
        coords: [
          [17.4540, 78.3740],
          [17.4470, 78.3880],
          [17.4380, 78.4010],
        ],
        rules: [
          'Dedicated drop-off bays mandatory for IT parks, malls & assembly halls abutting HITEC arterial road.',
          'No encroachment permitted inside peripheral fire-tender driveway (minimum 6.0m clear).',
        ],
        governingGO: 'TGFD Memo 3455/MSB/2026 & G.O.168',
      },
      {
        id: 'mdp-mall-1',
        type: 'MALL_COMMERCIAL',
        name: 'Inorbit Mall / Mindspace Commercial Cluster',
        areaOrWidth: 'Grade-A IT & Retail Zone',
        bufferRule: 'Commercial Parking Ratio & Aviation CCZM Check',
        restrictionLevel: 'COMMERCIAL BUFFER / TRAFFIC NOC',
        geometryKind: 'circle',
        coords: [17.4345, 78.3860],
        radiusM: 200,
        rules: [
          'Residential projects adjacent to IT/Mall clusters require strict setback compliance & sound buffering.',
          'Check AAI Colour-Coded Zoning Map (CCZM) top elevation AMSL cap before high-rise design.',
        ],
        governingGO: 'GSR 751(E) & G.O.Ms.No. 95/2026',
      },
    ],
  },
];
