import pandas as pd

def test_twelve_fictional_communities_across_regions(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/rural_communities.csv")
    assert len(df) == 12
    assert df["province_context"].nunique() == 12
    assert df["non_digital_channel_required"].all()

def test_exposure_profiles_reference_valid_communities(repo_root):
    coms = set(pd.read_csv(repo_root / "data/synthetic/rural_communities.csv")["community_id"])
    exp = pd.read_csv(repo_root / "data/synthetic/agricultural_exposure_scenarios.csv")
    assert set(exp["community_id"]).issubset(coms)
