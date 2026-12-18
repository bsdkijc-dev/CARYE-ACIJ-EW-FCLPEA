import pytest
import pandas as pd
from carye_acij_ew_fclpea.constants import DATASET_TARGETS

@pytest.mark.parametrize("name", sorted(DATASET_TARGETS.keys()))
def test_dataset_csv_all_synthetic_flag_true(repo_root, name):
    df = pd.read_csv(repo_root / f"data/synthetic/{name}.csv")
    assert (df["synthetic_flag"] == True).all()
    assert (df["data_origin"] == "SYNTHETIC_PILOT").all()

@pytest.mark.parametrize("name", sorted(DATASET_TARGETS.keys()))
def test_dataset_record_ids_unique(repo_root, name):
    df = pd.read_csv(repo_root / f"data/synthetic/{name}.csv")
    assert df["record_id"].is_unique

@pytest.mark.parametrize("name", sorted(DATASET_TARGETS.keys()))
def test_dataset_csv_no_empty_provenance(repo_root, name):
    df = pd.read_csv(repo_root / f"data/synthetic/{name}.csv")
    assert df["provenance_status"].notna().all()
