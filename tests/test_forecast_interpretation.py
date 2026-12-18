import pandas as pd
from carye_acij_ew_fclpea.governance.guards import detect_sensational_language

def test_all_interpretations_disclose_uncertainty_and_no_sensationalism(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/forecast_interpretation_scenarios.csv")
    assert df["uncertainty_included"].all()
    assert df["forecast_vs_obs_distinguished"].all()
    assert df["sensational_language_free"].all()
    for text in df["plain_language_summary"]:
        assert detect_sensational_language(str(text)) == []

def test_sensational_detector_catches_panic_phrases():
    assert detect_sensational_language("CATASTROPHE IMMINENT panic immediately!") != []
    assert detect_sensational_language("Bencana pasti terjadi besok pagi") != []
