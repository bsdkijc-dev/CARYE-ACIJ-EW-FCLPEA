import pytest
import pandas as pd
from carye_acij_ew_fclpea.evaluation.metrics import (
    compute_continuous_metrics,
    compute_warning_contingency_metrics,
    compute_consecutive_dry_days,
    classify_rainfall_deficit_pct,
)

def test_continuous_metrics_exact():
    res = compute_continuous_metrics([10.0, 20.0, 30.0], [12.0, 18.0, 33.0])
    assert res["mae"] == pytest.approx(2.3333, abs=1e-3)
    assert res["bias"] == pytest.approx(1.0, abs=1e-3)

def test_continuous_metrics_rejects_empty():
    with pytest.raises(ValueError):
        compute_continuous_metrics([], [])

def test_contingency_metrics_valid():
    res = compute_warning_contingency_metrics(hits=18, false_alarms=2, misses=2, correct_negatives=78)
    assert res["pod"] == 0.9
    assert res["false_alarm_rate"] == 0.1
    assert res["miss_rate"] == 0.1
    assert res["accuracy"] == 0.96

@pytest.mark.parametrize("bad_args", [(-1,0,0,1), (0,0,0,0)])
def test_contingency_metrics_rejects_invalid(bad_args):
    with pytest.raises(ValueError):
        compute_warning_contingency_metrics(*bad_args)

def test_consecutive_dry_days():
    assert compute_consecutive_dry_days([0.0, 0.2, 0.9, 5.0, 0.0, 0.0, 0.0, 0.0, 2.0]) == 4

@pytest.mark.parametrize("obs,norm,expected", [
    (95.0, 100.0, "NORMAL_MONITORING"),
    (70.0, 100.0, "PREPAREDNESS_ATTENTION"),
    (40.0, 100.0, "DEFICIT_HIGH_CHECK_OFFICIAL_BULLETIN"),
])
def test_rainfall_deficit_classification(obs, norm, expected):
    assert classify_rainfall_deficit_pct(obs, norm) == expected

def test_climate_observations_units_verified(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/climate_observation_scenarios.csv")
    assert df["unit_verified"].all()
