# CARYE-ACIJ-EW-FCLPEA v1.1.0

[![DOI](https://img.shields.io/badge/DOI-10.34740%2Fkaggle%2Fdsv%2F25597460-blue)](https://doi.org/10.34740/kaggle/dsv/25597460)

**Micro-Agent 62 — Community Affordable Rural Youth Agricultural Climate-Information Justice, Early Warning, Forecast Communication & Last-Mile Preparedness Employment Agent**

> **Authority Boundary:** Decision-support and justice-innovation information-service prototype only. NOT a meteorological authority, emergency-management authority, disaster-warning issuer, or legal adviser. Must NOT independently issue official weather warnings, declare disasters, or impersonate BMKG, BNPB, BPBD, or other competent public authorities.

## Phase 2 Synthetic Pilot Summary

- **29 Logical Datasets:** `6,982` synthetic rows (`CSV`, `Parquet`, `SQLite`, `DuckDB`) under `data/synthetic/`.
- **29 Draft 2020-12 JSON Schemas** under `data/schemas/`.
- **14 Python Subpackages** covering Modules 1–20 under `src/carye_acij_ew_fclpea/`.
- **18 Markdown Reports** under `reports/`.
- **Governance Registers** under `governance/`.
- **Zero-Additional-Cost Compliance:** Open-source Python stack only.

## Version 1.1.0

Please use this version, not 1.0.0. It corrects two legal dates, adds two laws and removes combinations that made no sense. All synthetic values are still invented, and the warning thresholds are not BMKG thresholds. Row IDs, row counts and columns of the synthetic tables are unchanged. See [CHANGELOG.md](CHANGELOG.md); every changed cell is in [reports/audit/changes_v1.1.0.csv](reports/audit/changes_v1.1.0.csv).

- **Dataset on Kaggle:** [CARYE Agent 62 Climate Justice Synthetic Pilot](https://www.kaggle.com/datasets/judicialcollege/carye-62-climate-info-justice-synthetic-pilot), with a [data check notebook](https://www.kaggle.com/code/judicialcollege/carye-62-climate-info-justice-data-check). The CSV and Parquet files here equal Kaggle version 3.
- **Only real content:** the six laws in `data/reference/verified_legal_anchors.csv` and the data portals in `data/reference/official_sources_verified.csv`.

## Tests

```bash
pip install -r requirements.txt
python -m pytest -q
```

## How to cite

Mustafa, Cecep (2027). CARYE Agent 62 Climate Justice Synthetic Pilot (version 1.1.0) [Data set]. Kaggle. https://doi.org/10.34740/kaggle/dsv/25597460 · ORCID: https://orcid.org/0000-0003-0037-497X

## Licence

Code and schemas: MIT. Synthetic data: CC BY 4.0, as on Kaggle. Official data stay under the terms of their sources.
