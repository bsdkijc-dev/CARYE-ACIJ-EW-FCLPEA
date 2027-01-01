# Changelog

## 1.1.0 (1 January 2027)

All values in the synthetic tables are still invented. This version removes combinations that made no sense and corrects legal dates. Columns, row IDs and row counts of the synthetic tables are unchanged. `created_at` and `schema_version` keep their old values because the table structure is the same.

**Real laws (`verified_legal_anchors.csv`)**
- Law 31/2009: in force since 1 October 2009 (was 30 September 2009).
- Law 14/2008: in force since 30 April 2010, two years after promulgation (Article 64). Version 1.0.0 gave the promulgation date. The JDIH BPK page also shows 30 April 2008.
- Two laws added for fields that had none: Law 16/2006 (agricultural extension) and Law 1/1970 (occupational safety).

**Law templates**
- Every regulation template points to the law of its field.
- Every provision belongs to a template of a fitting field.

**Warning thresholds**
- Each indicator has its own range: rainfall 50 to 150 mm, rainfall deficit 20 to 80 percent, dry days 10 to 60, temperature anomaly 0.5 to 5 °C. These ranges are invented. They are not BMKG thresholds.
- All rows are labelled EXPERIMENTAL_ASSUMPTION, because no row cites a source.

**Forecasts and observations**
- Invented times are spread over 2026 instead of one time stamp.
- The reference observation is taken at the end of the forecast period.
- Confidence falls with the horizon (24, 48, 72 hours).
- The plain-language text follows the linked forecast.
- The 14 observations flagged as missing have empty rainfall and temperature cells.

**Other rules**
- Seasonal outlook: El Niño rows are drier, La Niña rows wetter, neutral rows near normal.
- Drought: water access is adequate up to 20 dry days, strained up to 40, deficit_watch above.
- Data quality: stale_detection passes up to 24 hours.
- Matching pairs: water source and production type; hazard and animal production; advice and crop stage; barrier and group; source of pay and employer.
- No planting season for animals and fisheries.
- Delivery times have their own range per channel.
- Policy interventions take the debt flag from the linked scenario and the cost tier from its cost (low below 7 million rupiah, moderate up to 15.5 million, integrated above).

**Not changed**
- The 20 policy scenarios still follow a formula in the scenario number. The note in each row now says so.
- Placeholders: 150 regulation templates, 300 provisions, 300 evidence rows, 150 indicators.
- Community and production type are still drawn independently. Pay was not compared with minimum wages.

**In this repository**
- CSV, Parquet, SQLite and DuckDB hold the same values. The DuckDB file opens with DuckDB 1.0 or newer.
- Every changed cell is listed in `reports/audit/changes_v1.1.0.csv`. Tests for the corrections were added.

## [1.0.0] - 2026-12-18
- Phase 1 read-only audit completed.
- Phase 2 100% synthetic pilot scaffolded (6,982 records, 29 schemas, 18 reports).
