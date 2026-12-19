import json
from typing import Dict, List, Optional, Tuple
from .config import KB_DIR

CATALOG_PATH = KB_DIR / "14_MACHINE_EXECUTABLE_RULES_CATALOG.json"
RULES_CATALOG = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

# Direct Official Telangana BuildNow CDN PDF Links
OFFICIAL_GO_URLS: Dict[str, str] = {
    "GO_168_2012": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/1_GOMsNo_168_MA_UD_dt_07042012.pdf",
    "GO_7_2016": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/3_GOMsNo_7_MA_UD_dt_05012016.pdf",
    "GO_9_2016": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/22_GOMsNo_9_MA_UD_dt_05012016.pdf",
    "GO_135_2017": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/13_GOMsNo_135_MA_UD_dt_12052017.pdf",
    "GO_330_2017": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/7_GOMsNo_330_MA_UD_dt_28122017.jpg",
    "GO_50_2019": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/4_GOMsNo_50_MA_UD_dt_22042019.pdf",
    "GO_65_2019": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/5_GOMsNo_65_MA_UD_dt_31052019.jpg",
    "GO_62_2020": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/6_GOMsNo_62_MA_UD_dt_21032020.pdf",
    "GO_131_2020": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.131-MA-%26-UD%2C-dt.31.08.2020.pdf",
    "GO_102_2021": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO-102-dt-03-07-2021-declaration-of-commercial-roads.pdf",
    "GO_103_2021": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO-103-dt_03-07-2021-podium-parking.pdf",
    "GO_14_2022": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.14-MA%26UD-dt.24.01.2022-amendment-to-buildingrules.pdf",
    "MEMO_5544_2022": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/Memo-No.5544Plg1112022%2Cdt-19.04.2022.pdf",
    "MEMO_15579_2022": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/Memo-No.15579Plg1112022%2Cdt-22.12.2022.jpeg",
    "GO_235_2022": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.NO.235-MA-%26-UD-dt-12.12.2022.pdf",
    "GO_49_2023": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO-49-dt.31.3.2023-amendment-to-GO-168.pdf",
    "GO_50_2023": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.MsNo.50%2C-Dt.31.03.2023-with-Annexure.pdf",
    "GO_143_2024": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.143_24-09-2024.pdf",
    "GO_144_2024": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.144_24-09-2024.pdf",
    "GO_145_2024": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.145-for-reform3.pdf",
    "GO_148_2024": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.148_24-09-2024.pdf",
    "GO_68_2025": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.68_HMDA_EXPANSION_GO_12-03-2025.pdf",
    "GO_69_2025": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.69_FCDA_GO_12-03-2025.pdf",
    "GO_17_2025": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.17_23-07-2025.pdf",
    "GO_16_2026": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.16_TDR_policy_16-01-2026.pdf",
    "GO_45_2026": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO.Ms.No.45_Dt_05.02.2026.pdf",
    "GO_55_2026": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/GO.Ms.No.55_11-02-2026.pdf",
    "GO_95_2026": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/G.O.Ms.No.95-TDR-Utilization-21-03-2026.pdf",
    "GO_111_1996": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/39_GOMsNo_111_MA_UD_dt_08031996.pdf",
    "GO_336_1995": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/O_5_GOMsNo_336_MA_UD_dt_25071995.pdf",
    "GO_393_2013": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/14_GOMsNo_393_MA_UD_dt_14082013.pdf",
    "GO_363_2010": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/16_GOMsNo_363_MA_UD_dt_21082010.pdf",
    "GO_33_2013": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/27_GOMsNo_33_MA_UD_dt_24012013.pdf",
    "GO_470_2008": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/18_GOMsNo_470_MA_UD_dt_09072008.pdf",
    "GO_486_2007": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/9_GOMsNo_486MA_UD_dt_07072007.pdf",
    "GO_30_2014": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/12_GOMsNo_30_MA_UD_dt_28012014.pdf",
    "GO_34_2015": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/35_GO_34_Dt_17062015.pdf",
    "TGBPASS_ACT_2020": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/43_TS_bPASS_Act_12_of_2020.pdf",
    "TMA_2019": "https://tg-bn-website-assets.flowwlabs.tech/GOs-and-ACTs/44_Municipaliteis_Act_English.pdf",
    "CRIMINAL_PROVISIONS": "https://tg-bn-website-assets.flowwlabs.tech/navbar/Criminal-Provisions.pdf",
    "FIRE_CIRCULAR_2026": "https://fire.telangana.gov.in",
    "BUILDNOW_PORTAL": "https://buildnow.telangana.gov.in/",
}

# CURE 2026 3-Corporation Locality & Zone Directory (G.O.Ms.No.55 dt 11-02-2026)
CURE_ZONE_TO_CORP: Dict[str, str] = {
    "serilingampally": "Cyberabad Municipal Corporation",
    "kukatpally": "Cyberabad Municipal Corporation",
    "qutbullapur": "Cyberabad Municipal Corporation",
    "malkajgiri": "Malkajgiri Municipal Corporation",
    "uppal": "Malkajgiri Municipal Corporation",
    "l.b. nagar": "Malkajgiri Municipal Corporation",
    "lb nagar": "Malkajgiri Municipal Corporation",
    "khairatabad": "Greater Hyderabad Municipal Corporation (GHMC)",
    "secunderabad": "Greater Hyderabad Municipal Corporation (GHMC)",
    "charminar": "Greater Hyderabad Municipal Corporation (GHMC)",
    "golconda": "Greater Hyderabad Municipal Corporation (GHMC)",
    "rajendranagar": "Greater Hyderabad Municipal Corporation (GHMC)",
    "shamshabad": "Greater Hyderabad Municipal Corporation (GHMC)",
}

LOCALITY_TO_CURE_ZONE: Dict[str, Tuple[str, str]] = {
    # Cyberabad MC
    "gachibowli": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "madhapur": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "kondapur": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "miyapur": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "chandanagar": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "hafeezpet": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "nanakramguda": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "raidurg": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "raidurgam": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "khajaguda": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "nallagandla": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "tellapur": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "serilingampally": ("Serilingampally Zone", "Cyberabad Municipal Corporation"),
    "kukatpally": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "kphb": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "moosapet": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "balanagar": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "nizampet": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "bachupally": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "pragathi nagar": ("Kukatpally Zone", "Cyberabad Municipal Corporation"),
    "qutbullapur": ("Qutbullapur Zone", "Cyberabad Municipal Corporation"),
    "jeedimetla": ("Qutbullapur Zone", "Cyberabad Municipal Corporation"),
    "kompally": ("Qutbullapur Zone", "Cyberabad Municipal Corporation"),
    "suchitra": ("Qutbullapur Zone", "Cyberabad Municipal Corporation"),
    "dundigal": ("Qutbullapur Zone", "Cyberabad Municipal Corporation"),
    "bowrampet": ("Qutbullapur Zone", "Cyberabad Municipal Corporation"),
    # Malkajgiri MC
    "malkajgiri": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "alwal": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "yapral": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "sainikpuri": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "kapra": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "dammaiguda": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "nagaram": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "jawaharnagar": ("Malkajgiri Zone", "Malkajgiri Municipal Corporation"),
    "uppal": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "habsiguda": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "nacharam": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "mallapur": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "boduppal": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "peerzadiguda": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "medipally": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "pocharam": ("Uppal Zone", "Malkajgiri Municipal Corporation"),
    "l.b. nagar": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "lb nagar": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "vanasthalipuram": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "hayathnagar": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "nagole": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "kothapet": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "saroornagar": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "badangpet": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "meerpet": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "balapur": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "turkayamjal": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    "adibatla": ("L.B. Nagar Zone", "Malkajgiri Municipal Corporation"),
    # GHMC
    "banjara hills": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "jubilee hills": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "khairatabad": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "punjagutta": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "somajiguda": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "ameerpet": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "mehdipatnam": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "himayatnagar": ("Khairatabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "secunderabad": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "begumpet": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "marredpally": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "west marredpally": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "east marredpally": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "trimulgherry": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "bowenpally": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "tarnaka": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "amberpet": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "musheerabad": ("Secunderabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "charminar": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "malakpet": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "santoshnagar": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "saidabad": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "yakutpura": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "chandrayangutta": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "falaknuma": ("Charminar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "golconda": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "tolichowki": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "shaikpet": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "manikonda": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "narsingi": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "puppalaguda": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "kokapet": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "gandipet": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "karwan": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "asifnagar": ("Golconda Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "rajendranagar": ("Rajendranagar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "attapur": ("Rajendranagar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "bandlaguda jagir": ("Rajendranagar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "kismatpur": ("Rajendranagar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "budvel": ("Rajendranagar Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "shamshabad": ("Shamshabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "jalpally": ("Shamshabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
    "mamidipally": ("Shamshabad Zone", "Greater Hyderabad Municipal Corporation (GHMC)"),
}

# 56 FCDA Revenue Villages (G.O.Ms.No. 69 dt 12-03-2025)
FCDA_56_VILLAGES = {
    "konapur", "ramanuthula", "kappapahad", "ramreddyguda", "toolekalan", "turkaguda",
    "yeliminedu", "yerrakunta", "tadlakalva", "cherikonda pattikalwakurthy",
    "cherikonda pattipadkal", "ekrajguda", "kadthal", "karkalpahad", "mudwin",
    "dasarlapally", "annojiguda", "debbadaguda", "gudoor", "gummadavalle", "kandukur",
    "gafoornagar", "lemoor", "meerkhanpet", "mohammadnagar", "mucherla", "panjaguda",
    "rachloor", "sarvaravulapalle", "thimmaipalle", "timmapur", "mohabatnagar",
    "thummaloor", "agapally", "nomula", "mallikarjunaguda", "chowderpalle", "gungal",
    "kothapalle", "kurmidda", "medpalle", "malkizguda", "mogullavampu", "nakkarta",
    "nanaknagar", "nandiwanaparthy", "nazdik singaram", "thakkellapally", "thatiparthy",
    "tulekhurd", "yacharam", "chinthapatla", "nallavelly",
}

# Representative & Major G.O.Ms.No.111 Catchment Villages (84 Villages across Moinabad, Shankarpally, Shamshabad, Rajendranagar, Chevella, Shabad, Kothur)
GO_111_CATCHMENT_VILLAGES = {
    "janwada", "aziznagar", "chilkur", "himayatsagar", "gandipet", "khanapur",
    "vattinagulapally", "moinabad", "peddamangalaram", "chinnamangalaram", "surangal",
    "kanakamamidi", "nagireddyguda", "brundavanpur", "amednagar", "kethireddypally",
    "motukupally", "narkhuda", "sultanpalli", "kotwalguda", "tondapalli", "peddashapur",
    "palmakula", "shankerpally catchment", "mirzaguda", "maharajpet", "gopularam",
    "proddutur", "tangutoor", "yelkaguda", "devuni erravally", "venkatapur (moinabad)",
    "bakaram jagir", "sajjanpally", "chandippa", "reddipally",
}

# 12 RCI-DRDL 1500m Restricted Development Zone Villages (G.O.Ms.No.393 dt 14-08-2013)
RCI_DRDL_12_VILLAGES = {
    "roshanuddowla", "balapur", "venkatapur (balapur)", "sultanpur (balapur)",
    "renukapur", "chintalkunta", "nadargul", "kurmalguda",
}

# Hakimpet IAF Air Funnel Villages (G.O.Ms.No.336 dt 25-07-1995)
HAKIMPET_FUNNEL_VILLAGES = {
    "yapral", "pothaipally", "thumkunta", "kompally", "singaipally", "kowkur", "jawaharnagar",
}


def statutory_road_width_m(value: float, unit: str) -> float:
    """Converts Feet to Statutory Meters using Rule 5(f)(xvii) of G.O.Ms.No.168/2012 (Page 11)."""
    if unit.upper() == "M":
        return round(float(value), 2)
    ft_map = {
        10.0: 3.0,
        20.0: 6.0,
        25.0: 7.5,
        30.0: 9.0,
        40.0: 12.0,
        50.0: 15.0,
        60.0: 18.0,
        80.0: 24.0,
        100.0: 30.0,
        120.0: 36.0,
        150.0: 45.0,
        200.0: 60.0,
    }
    rounded_ft = round(float(value), 1)
    if rounded_ft in ft_map:
        return ft_map[rounded_ft]
    # Check within 0.2 ft tolerance
    for k_ft, v_m in ft_map.items():
        if abs(value - k_ft) <= 0.25:
            return v_m
    return round(float(value) * 0.3048, 2)


def resolve_cure_corporation(locality: str, revenue_village: str, mandal: str, explicit_zone: Optional[str]) -> Tuple[bool, str, str]:
    """Returns (is_in_cure, zone_label, corporation_name)."""
    if revenue_village.strip().lower() in FCDA_56_VILLAGES:
        return (False, "FCDA Future City Zone", "Future City Development Authority (FCDA)")

    if explicit_zone:
        z_clean = explicit_zone.lower().replace("zone", "").strip()
        for zk, corp in CURE_ZONE_TO_CORP.items():
            if zk in z_clean:
                return (True, explicit_zone, corp)

    for probe in [locality, revenue_village, mandal]:
        key = probe.strip().lower()
        if key in LOCALITY_TO_CURE_ZONE:
            return (True, LOCALITY_TO_CURE_ZONE[key][0], LOCALITY_TO_CURE_ZONE[key][1])

    return (False, "HMDA Extended Metropolitan Belt", "HMDA / Concerned Municipality")
