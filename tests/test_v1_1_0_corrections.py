"""Checks for the corrections of version 1.1.0 and for equal values in all four formats."""
import sqlite3
from pathlib import Path

import duckdb
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
SYN = ROOT / "data/synthetic"
TABLES = sorted(p.stem for p in SYN.glob("*.parquet"))


def load(name):
    return pd.read_csv(SYN / f"{name}.csv")


def plain(df):
    """Same form for all formats: text, with empty cells as an empty string and flags as 0 or 1."""
    out = df.astype(object).where(df.notna(), "")
    return out.map(lambda v: int(v) if isinstance(v, bool) or type(v).__name__ == "bool_" else v)


@pytest.mark.parametrize("table", TABLES)
def test_same_values_in_all_formats(table):
    csv = plain(load(table))
    with sqlite3.connect(SYN / "carye_62_synthetic.sqlite") as con:
        lite = pd.read_sql(f"SELECT * FROM {table}", con)
    with duckdb.connect(str(SYN / "carye_62_synthetic.duckdb"), read_only=True) as con:
        duck = con.execute(f"SELECT * FROM {table}").fetchdf()
    for other in (pd.read_parquet(SYN / f"{table}.parquet"), lite, duck):
        assert list(other.columns) == list(csv.columns)
        assert plain(other).values.tolist() == csv.values.tolist()


def test_laws():
    laws = pd.read_csv(ROOT / "data/reference/verified_legal_anchors.csv").set_index("instrument_id")
    assert laws.loc["LEG-UU-31-2009", "effective_date"] == "2009-10-01"
    assert laws.loc["LEG-UU-14-2008", "effective_date"] == "2010-04-30"
    reg = load("regulatory_instruments")
    assert reg.verified_anchor_ref.isin(laws.index).all()
    assert (reg.groupby("domain").verified_anchor_ref.nunique() == 1).all()


def test_thresholds_are_assumptions_in_range():
    df = load("early_warning_threshold_scenarios")
    limits = {"rainfall_24h_mm": (50, 150), "rainfall_deficit_pct": (20, 80), "consecutive_dry_days": (10, 60), "temp_anomaly_c": (0.5, 5)}
    assert all(limits[i][0] <= v <= limits[i][1] for i, v in zip(df.indicator_name, df.threshold_value))
    assert (df.threshold_provenance == "EXPERIMENTAL_ASSUMPTION").all()


def test_missing_observations_are_empty():
    df = load("climate_observation_scenarios")
    assert (df.rainfall_mm.isna() == df.missing_value_flag).all()
    assert (df.temp_max_c.isna() == df.missing_value_flag).all()


def test_linked_values_fit():
    water = ["aquaculture", "small_scale_fisheries"]
    seg = load("aggregate_producer_segments")
    assert seg[seg.water_dependency == "tidal_pond"].producer_system.isin(water).all()
    live = load("livestock_aquaculture_preparedness_scenarios")
    assert live[live.hazard_focus.isin(["pond_overflow", "tidal_flood"])].producer_system.isin(water).all()
    season = load("seasonal_climate_scenarios")
    assert (season[season.enso_phase == "el_nino_watch"].rainfall_anomaly_pct < 0).all()
    assert (season[season.enso_phase == "la_nina_watch"].rainfall_anomaly_pct > 0).all()
    pol = load("policy_interventions").merge(load("policy_simulation_20_scenarios"), on="scenario_number")
    assert (pol.non_debt_first == pol.non_debt_first_recovery).all()
