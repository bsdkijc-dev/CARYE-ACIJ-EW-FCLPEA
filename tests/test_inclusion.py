import pandas as pd
from carye_acij_ew_fclpea.constants import INCLUSION_GROUPS

def test_all_inclusion_groups_covered_without_smartphone_only_assumption(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/inclusion_scenarios.csv")
    assert set(df["target_group"]) == set(INCLUSION_GROUPS)
    assert (df["smartphone_only_assumed"] == False).all()
    assert df["non_digital_fallback"].notna().all()
