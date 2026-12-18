import pytest
import pandas as pd
from carye_acij_ew_fclpea.constants import INTERNAL_WARNING_STATES, THRESHOLD_PROVENANCE_TYPES
from carye_acij_ew_fclpea.governance.guards import check_warning_state_authority

def test_threshold_dataset_valid_provenance(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/early_warning_threshold_scenarios.csv")
    assert set(df["internal_state"]).issubset(set(INTERNAL_WARNING_STATES))
    assert set(df["threshold_provenance"]).issubset(set(THRESHOLD_PROVENANCE_TYPES))

@pytest.mark.parametrize("state,ref,approved,allowed", [
    ("NORMAL_MONITORING", None, False, True),
    ("PREPAREDNESS_ATTENTION", None, False, True),
    ("OFFICIAL_WARNING_REFERENCE", None, False, False),
    ("OFFICIAL_WARNING_REFERENCE", "BMKG-CAP-001", False, False),
    ("OFFICIAL_WARNING_REFERENCE", "BMKG-CAP-001", True, True),
    ("FAKE_EMERGENCY_LEVEL", "REF", True, False),
])
def test_authority_gate_states(state, ref, approved, allowed):
    res = check_warning_state_authority(state, ref, approved)
    assert res["allowed"] is allowed
