# 17. Policy Simulation and Justice Evaluation Report

**Agent:** `CARYE-ACIJ-EW-FCLPEA` v1.0.0 | **Status:** Synthetic Pilot (`SYNTHETIC_PILOT`, seed `20261218`) | **Generated:** `2026-12-18T15:09:54+07:00`

> **Authority Boundary:** Decision-support and justice-innovation information-service prototype only. NOT a meteorological authority, emergency-management authority, disaster-warning issuer, or legal adviser. Must NOT independently issue official weather warnings, declare disasters, or impersonate BMKG, BNPB, BPBD, or other competent public authorities.

## Scope & Key Findings

This Phase 2 report documents the verified synthetic pilot specification covering **29 logical datasets** (6,982 total synthetic records), **12 paid rural youth occupations**, **20 simulated policy scenarios**, and **24 JPAIS integration boundaries**.

## Verification & Separation

- Observed/official public references are stored strictly under `data/reference/`.
- Synthetic scenarios are stored strictly under `data/synthetic/` with `synthetic_flag=True`.
- No real warnings were issued, and no external communities or agencies were contacted.

## 20-Scenario Simulation Summary (Synthetic Assumptions Only)

| ID | Scenario | Est. Reach % | Vulnerable Reach % | Lead Time (h) | Paid Youth Roles | Loss Avoided % |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| SCN-01 | No accessible climate information (baseline exclusion) | 18.0 | 8.0 | 0 | 0 | 0.0 |
| SCN-02 | Official forecasts published but untranslated | 31.0 | 17.0 | 6 | 0 | 7.8 |
| SCN-03 | Plain-language forecast interpretation introduced | 49.2 | 45.2 | 19.5 | 2 | 9.7 |
| SCN-04 | Community radio information pathway | 51.6 | 47.6 | 22.0 | 2 | 11.6 |
| SCN-05 | Cooperative dissemination relay | 54.0 | 50.0 | 24.5 | 2 | 13.5 |
| SCN-06 | Redundant multi-channel early-warning communication | 56.4 | 52.4 | 27.0 | 2 | 15.4 |
| SCN-07 | Drought preparedness intervention | 58.8 | 54.8 | 29.5 | 2 | 17.3 |
| SCN-08 | Excess rainfall preparedness | 61.2 | 57.2 | 32.0 | 2 | 19.2 |
| SCN-09 | Flood preparedness | 63.6 | 59.6 | 34.5 | 2 | 21.1 |
| SCN-10 | Heat-stress preparedness | 66.0 | 62.0 | 37.0 | 2 | 23.0 |
| SCN-11 | Agricultural seasonal calendar service | 68.4 | 64.4 | 39.5 | 2 | 24.9 |
| SCN-12 | Community climate monitoring (clearly labelled) | 70.8 | 66.8 | 42.0 | 2 | 26.8 |
| SCN-13 | Agricultural extension coordination | 73.2 | 69.2 | 44.5 | 2 | 28.7 |
| SCN-14 | Livestock climate-information service | 75.6 | 71.6 | 47.0 | 2 | 30.6 |
| SCN-15 | Aquaculture climate-information service | 78.0 | 74.0 | 49.5 | 2 | 32.5 |
| SCN-16 | Inclusive, non-digital-first early-warning access | 80.4 | 79.4 | 52.0 | 4 | 34.4 |
| SCN-17 | Rural youth climate-information employment programme | 82.8 | 81.8 | 54.5 | 12 | 36.3 |
| SCN-18 | Local climate-service enterprise procurement | 85.2 | 84.2 | 57.0 | 4 | 38.2 |
| SCN-19 | Integrated climate and agricultural insurance information | 87.6 | 86.6 | 59.5 | 4 | 40.1 |
| SCN-20 | Integrated climate-information justice, preparedness, and non-debt-first recovery | 90.0 | 89.0 | 62.0 | 8 | 42.0 |
