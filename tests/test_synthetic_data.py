import json
import sqlite3
import duckdb
import pandas as pd
import pytest
from carye_acij_ew_fclpea.constants import DATASET_TARGETS, JPAIS_INTEGRATION_AGENTS
from carye_acij_ew_fclpea.evaluation.simulator import run_policy_simulations
from carye_acij_ew_fclpea.governance.guards import check_zero_cost_compliance

@pytest.mark.parametrize("name", sorted(DATASET_TARGETS.keys()))
def test_sqlite_duckdb_parquet_row_counts_match(repo_root, name):
    expected = DATASET_TARGETS[name]
    pq = pd.read_parquet(repo_root / f"data/synthetic/{name}.parquet")
    assert len(pq) == expected
    con_sq = sqlite3.connect(repo_root / "data/synthetic/carye_62_synthetic.sqlite")
    sq_cnt = con_sq.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
    con_sq.close()
    assert sq_cnt == expected
    con_dk = duckdb.connect(str(repo_root / "data/synthetic/carye_62_synthetic.duckdb"), read_only=True)
    dk_cnt = con_dk.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
    con_dk.close()
    assert dk_cnt == expected

def test_twenty_policy_scenarios_generated():
    sims = run_policy_simulations()
    assert len(sims) == 20
    assert all(s["synthetic_flag"] is True for s in sims)

def test_eighteen_reports_exist(repo_root):
    reports = list((repo_root / "reports").rglob("*.md"))
    assert len(reports) == 18

def test_jpais_integration_contracts_24_agents(repo_root):
    df = pd.read_csv(repo_root / "data/reference/jpais_integration_contracts.csv")
    assert len(df) == len(JPAIS_INTEGRATION_AGENTS) == 24

def test_zero_cost_compliance_guard():
    assert check_zero_cost_compliance([{"name": "python", "monthly_cost_usd": 0, "auto_converting_trial": False}])["compliant"] is True
    assert check_zero_cost_compliance([{"name": "paid_api", "monthly_cost_usd": 49, "auto_converting_trial": False}])["compliant"] is False

def test_sha256_manifest_non_empty(repo_root):
    manifest = json.loads((repo_root / "data/manifests/sha256_manifest.json").read_text(encoding="utf-8"))
    assert len(manifest) >= 100
