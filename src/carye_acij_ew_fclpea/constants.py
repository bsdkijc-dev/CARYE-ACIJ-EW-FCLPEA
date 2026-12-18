"""Canonical constants, controlled vocabularies, and guardrails for CARYE-ACIJ-EW-FCLPEA v1.0."""

AGENT_ID = "CARYE-ACIJ-EW-FCLPEA"
AGENT_NUMBER = 62
AGENT_VERSION = "1.0.0"
SCHEMA_VERSION = "1.0.0"
SEED = 20261218
CREATED_AT_ISO = "2026-12-18T15:09:54+07:00"

AUTHORITY_DISCLAIMER = (
    "Decision-support and justice-innovation information-service prototype only. "
    "NOT a meteorological authority, emergency-management authority, disaster-warning issuer, "
    "or legal adviser. Must NOT independently issue official weather warnings, declare disasters, "
    "or impersonate BMKG, BNPB, BPBD, or other competent public authorities."
)

PROTECTED_AUTHORITIES = ("BMKG", "BNPB", "BPBD", "KEMENTAN", "BIG", "KEMENTERIAN_PU_SDA")

INTERNAL_WARNING_STATES = (
    "NORMAL_MONITORING",
    "PREPAREDNESS_ATTENTION",
    "OFFICIAL_WARNING_REFERENCE",
)

THRESHOLD_PROVENANCE_TYPES = (
    "OFFICIAL_GUIDANCE",
    "VALIDATED_SCIENCE",
    "EXPERIMENTAL_ASSUMPTION",
)

HAZARD_CLASSES = (
    "meteorological",
    "hydrological",
    "agricultural",
    "geological",
)

HAZARD_TYPES = (
    ("drought", "meteorological"),
    ("extreme_rainfall", "meteorological"),
    ("heatwave_heat_stress", "meteorological"),
    ("strong_winds", "meteorological"),
    ("storms", "meteorological"),
    ("enso_el_nino", "meteorological"),
    ("enso_la_nina", "meteorological"),
    ("extreme_seasonal_variability", "meteorological"),
    ("flood", "hydrological"),
    ("flash_flood", "hydrological"),
    ("coastal_tidal_flooding", "hydrological"),
    ("water_scarcity", "hydrological"),
    ("agricultural_drought", "agricultural"),
    ("wildfire", "agricultural"),
    ("landslide", "geological"),
)

# Exact target row counts from Master Prompt Section 5
DATASET_TARGETS = {
    "rural_communities": 12,
    "aggregate_producer_segments": 600,
    "aggregate_youth_segments": 600,
    "agricultural_categories": 120,
    "climate_hazard_scenarios": 250,
    "climate_forecast_scenarios": 300,
    "climate_observation_scenarios": 300,
    "agricultural_exposure_scenarios": 250,
    "seasonal_climate_scenarios": 200,
    "early_warning_threshold_scenarios": 200,
    "forecast_interpretation_scenarios": 250,
    "warning_communication_scenarios": 300,
    "anticipatory_action_scenarios": 200,
    "drought_preparedness_scenarios": 200,
    "flood_preparedness_scenarios": 200,
    "crop_preparedness_scenarios": 200,
    "livestock_aquaculture_preparedness_scenarios": 150,
    "community_monitoring_scenarios": 200,
    "youth_climate_employment_profiles": 400,
    "climate_literacy_scenarios": 200,
    "inclusion_scenarios": 200,
    "climate_data_quality_scenarios": 200,
    "misinformation_scenarios": 200,
    "climate_service_enterprise_scenarios": 150,
    "regulatory_instruments": 150,
    "regulatory_provisions": 300,
    "evidence_records": 300,
    "policy_interventions": 200,
    "evaluation_indicators": 150,
}

# 12 Paid Rural Youth Occupations (Module 13)
YOUTH_OCCUPATIONS = (
    "community_climate_information_assistant",
    "agricultural_forecast_communication_assistant",
    "climate_data_verification_assistant",
    "weather_observation_administration_assistant",
    "early_warning_dissemination_coordinator",
    "agricultural_preparedness_assistant",
    "community_climate_information_facilitator",
    "climate_data_quality_technician",
    "agricultural_seasonal_information_assistant",
    "community_resilience_operations_assistant",
    "climate_information_accessibility_assistant",
    "local_climate_service_enterprise_operator",
)

COMMUNICATION_CHANNELS = (
    "community_radio",
    "village_noticeboard",
    "extension_network",
    "cooperative_relay",
    "authorised_sms",
    "messaging_app",
    "community_meeting",
    "printed_notice",
    "local_facilitator",
    "accessible_audio_digital",
)

PRODUCER_SYSTEMS = (
    "rainfed_crops",
    "irrigated_crops",
    "horticulture",
    "plantation_crops",
    "livestock",
    "poultry",
    "aquaculture",
    "small_scale_fisheries",
)

INCLUSION_GROUPS = (
    "women_producers",
    "older_residents",
    "rural_youth",
    "persons_with_disabilities",
    "remote_village_households",
    "low_literacy_households",
    "non_smartphone_users",
    "low_connectivity_areas",
    "minority_language_communities",
)

# 20 Required Policy Simulation Scenarios (Section 11)
POLICY_SCENARIOS = [
    (1, "No accessible climate information (baseline exclusion)", "baseline", 0),
    (2, "Official forecasts published but untranslated", "information_raw", 1200000),
    (3, "Plain-language forecast interpretation introduced", "translation", 4500000),
    (4, "Community radio information pathway", "last_mile_channel", 6800000),
    (5, "Cooperative dissemination relay", "last_mile_channel", 5400000),
    (6, "Redundant multi-channel early-warning communication", "last_mile_channel", 12500000),
    (7, "Drought preparedness intervention", "preparedness", 9200000),
    (8, "Excess rainfall preparedness", "preparedness", 8600000),
    (9, "Flood preparedness", "preparedness", 11000000),
    (10, "Heat-stress preparedness", "preparedness", 6200000),
    (11, "Agricultural seasonal calendar service", "advisory", 5900000),
    (12, "Community climate monitoring (clearly labelled)", "monitoring", 7400000),
    (13, "Agricultural extension coordination", "coordination", 6500000),
    (14, "Livestock climate-information service", "sector_service", 7100000),
    (15, "Aquaculture climate-information service", "sector_service", 7600000),
    (16, "Inclusive, non-digital-first early-warning access", "inclusion", 10400000),
    (17, "Rural youth climate-information employment programme", "employment", 24000000),
    (18, "Local climate-service enterprise procurement", "enterprise", 15500000),
    (19, "Integrated climate and agricultural insurance information", "protection", 8800000),
    (20, "Integrated climate-information justice, preparedness, and non-debt-first recovery", "integrated", 32000000),
]

JPAIS_INTEGRATION_AGENTS = {
    5: "Household poverty exit",
    6: "Local demand and income opportunities",
    7: "Skills-to-jobs conversion",
    8: "Social protection referral",
    14: "Local economic demand",
    16: "Income shock recovery",
    17: "Household financial resilience",
    20: "Local employment ecosystem",
    21: "Agricultural production and food value chains",
    22: "Productive energy infrastructure",
    23: "Water security",
    24: "Disaster risk and livelihood continuity (parent disaster-risk owner)",
    27: "Skills recognition",
    29: "Digital connectivity",
    31: "Cooperative infrastructure",
    41: "Digital public services",
    44: "Insurance and social risk protection",
    54: "Green jobs and climate-resilient livelihoods",
    55: "Water and blue-green infrastructure",
    56: "Agricultural logistics and cold chain",
    58: "Agricultural equipment and technical services",
    59: "Agricultural market access",
    60: "Agricultural working capital and receivables",
    61: "Agricultural insurance, parametric protection, and claims support (insurance owner)",
}

VERIFIED_OFFICIAL_SOURCES = [
    {
        "source_id": "SRC-BMKG-FCST-001",
        "institution": "BMKG",
        "dataset_name": "Data Prakiraan Cuaca Terbuka (adm4 kelurahan/desa)",
        "official_url": "https://www.bmkg.go.id/data/prakiraan-cuaca",
        "endpoint_pattern": "https://api.bmkg.go.id/publik/prakiraan-cuaca?adm4={kode_wilayah}",
        "format": "JSON",
        "spatial_resolution": "Kelurahan/Desa (adm4)",
        "temporal_horizon": "3 days ahead, updated 2x daily",
        "rate_limit": "60 requests/min/IP",
        "license_terms": "Open public data; mandatory attribution to BMKG",
        "verification_status": "VERIFIED_PUBLIC_2026-12-18",
    },
    {
        "source_id": "SRC-BMKG-CAP-002",
        "institution": "BMKG",
        "dataset_name": "Data Peringatan Dini Cuaca (Nowcast RSS & CAP XML)",
        "official_url": "https://data.bmkg.go.id/peringatan-dini-cuaca/",
        "endpoint_pattern": "https://www.bmkg.go.id/alerts/nowcast/id",
        "format": "XML (RSS & CAP)",
        "spatial_resolution": "Province RSS -> Kecamatan CAP XML",
        "temporal_horizon": "Real-time updated as issued",
        "rate_limit": "60 requests/min/IP",
        "license_terms": "Open public data; mandatory attribution to BMKG",
        "verification_status": "VERIFIED_PUBLIC_2026-12-18",
    },
    {
        "source_id": "SRC-BNPB-INARISK-003",
        "institution": "BNPB",
        "dataset_name": "InaRISK Multi-Hazard Risk Atlas",
        "official_url": "https://inarisk.bnpb.go.id/",
        "endpoint_pattern": "Web portal (bulk API terms pending verification)",
        "format": "Web GIS / Spatial",
        "spatial_resolution": "38 provinces, 514 kabupaten/kota",
        "temporal_horizon": "Periodic national risk assessment",
        "rate_limit": "Not publicly specified",
        "license_terms": "Public web access; verify bulk reuse terms before ingestion",
        "verification_status": "ACCESS_BARRIER_API_TERMS_PENDING",
    },
    {
        "source_id": "SRC-KEMENTAN-SDP-004",
        "institution": "Kementerian Pertanian",
        "dataset_name": "Satu Data Pertanian",
        "official_url": "https://sdp.pertanian.go.id/",
        "endpoint_pattern": "Portal download (dataset-specific)",
        "format": "CSV / Publications / Geospatial",
        "spatial_resolution": "Province / National",
        "temporal_horizon": "Annual / Outlook (some legacy series end 2021)",
        "rate_limit": "Not publicly specified",
        "license_terms": "Satu Data Indonesia principles; verify per dataset",
        "verification_status": "VERIFIED_PUBLIC_LAG_NOTED",
    },
    {
        "source_id": "SRC-BIG-GEO-005",
        "institution": "Badan Informasi Geospasial (BIG)",
        "dataset_name": "Geoportal / Ina-Geoportal",
        "official_url": "https://geoportal.big.go.id/",
        "endpoint_pattern": "Registration required",
        "format": "GIS / Shapefile / Web Service",
        "spatial_resolution": "National base maps",
        "temporal_horizon": "Periodic updates",
        "rate_limit": "Account-governed",
        "license_terms": "Free account registration required",
        "verification_status": "ACCESS_BARRIER_REGISTRATION_REQUIRED",
    },
    {
        "source_id": "SRC-PU-SDA-006",
        "institution": "Kementerian PU (Ditjen SDA)",
        "dataset_name": "BHLK SITHALA & Water Resources Data Center (WRDC)",
        "official_url": "https://pdsda.sda.pu.go.id/",
        "endpoint_pattern": "Web portal (https://sda.pu.go.id/balai/bhlk/)",
        "format": "Web portal / Hydrology & water quality",
        "spatial_resolution": "38 BBWS/BWS, 128 Wilayah Sungai",
        "temporal_horizon": "Real-time & periodic",
        "rate_limit": "Not publicly specified",
        "license_terms": "Verify programmatic reuse terms before ingestion",
        "verification_status": "ACCESS_BARRIER_API_TERMS_PENDING",
    },
]

VERIFIED_LEGAL_ANCHORS = [
    {
        "instrument_id": "LEG-UU-31-2009",
        "official_title": "Undang-Undang Nomor 31 Tahun 2009 tentang Meteorologi, Klimatologi, dan Geofisika",
        "issuing_institution": "Pemerintah RI / DPR RI (JDIH BMKG)",
        "effective_date": "2009-09-30",
        "effective_status": "Berlaku",
        "official_url": "https://jdih.bmkg.go.id/dokumen/detail/4378",
        "verification_status": "VERIFIED_2026-12-18",
    },
    {
        "instrument_id": "LEG-UU-24-2007",
        "official_title": "Undang-Undang Nomor 24 Tahun 2007 tentang Penanggulangan Bencana",
        "issuing_institution": "Pemerintah RI / DPR RI (JDIH BPK)",
        "effective_date": "2007-04-26",
        "effective_status": "Berlaku",
        "official_url": "https://peraturan.bpk.go.id/Details/39901/uu-no-24-tahun-2007",
        "verification_status": "VERIFIED_2026-12-18",
    },
    {
        "instrument_id": "LEG-UU-14-2008",
        "official_title": "Undang-Undang Nomor 14 Tahun 2008 tentang Keterbukaan Informasi Publik",
        "issuing_institution": "Pemerintah RI / DPR RI (JDIH BPK)",
        "effective_date": "2008-04-30",
        "effective_status": "Berlaku",
        "official_url": "https://peraturan.bpk.go.id/Details/39047/uu-no-14-tahun-2008",
        "verification_status": "VERIFIED_2026-12-18",
    },
    {
        "instrument_id": "LEG-UU-27-2022",
        "official_title": "Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi",
        "issuing_institution": "Pemerintah RI / DPR RI (JDIH BPK)",
        "effective_date": "2022-10-17",
        "effective_status": "Berlaku",
        "official_url": "https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022",
        "verification_status": "VERIFIED_2026-12-18",
    },
]
