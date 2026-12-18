import pandas as pd

def test_drought_preparedness_separates_obs_and_model(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/drought_preparedness_scenarios.csv")
    assert df["obs_vs_model_separated"].all()

def test_flood_preparedness_blocks_unsafe_instructions(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/flood_preparedness_scenarios.csv")
    assert df["official_flood_warning_anchored"].all()
    assert df["unsafe_crossing_instructions_blocked"].all()

def test_community_monitoring_disclaimers(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/community_monitoring_scenarios.csv")
    assert df["distinct_from_official_station"].all()
    assert df["uncalibrated_disclaimer_present"].all()
    assert (df["observers_recruited"] == False).all()
