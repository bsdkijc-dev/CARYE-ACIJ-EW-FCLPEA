import pandas as pd
import pytest
from carye_acij_ew_fclpea.constants import DATASET_TARGETS
from carye_acij_ew_fclpea.governance.guards import validate_no_pii_or_exact_geo

@pytest.mark.parametrize("name", sorted(DATASET_TARGETS.keys()))
def test_no_pii_columns_in_any_dataset(repo_root, name):
    df = pd.read_csv(repo_root / f"data/synthetic/{name}.csv")
    ok, errs = validate_no_pii_or_exact_geo({c: "x" for c in df.columns})
    assert ok, errs

def test_pii_validator_rejects_nik_and_gps():
    ok, _ = validate_no_pii_or_exact_geo({"nik": "123456", "exact_gps": "-6.2,106.8"})
    assert ok is False
