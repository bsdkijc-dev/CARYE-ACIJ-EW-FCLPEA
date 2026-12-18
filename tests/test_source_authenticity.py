import pandas as pd
import pytest
from carye_acij_ew_fclpea.constants import VERIFIED_OFFICIAL_SOURCES, VERIFIED_LEGAL_ANCHORS

def test_verified_sources_count():
    assert len(VERIFIED_OFFICIAL_SOURCES) >= 6

@pytest.mark.parametrize("src", VERIFIED_OFFICIAL_SOURCES)
def test_source_has_official_https_and_license(src):
    assert src["official_url"].startswith("https://")
    assert src["license_terms"]
    assert src["verification_status"]

def test_bmkg_attribution_required():
    bmkg = [s for s in VERIFIED_OFFICIAL_SOURCES if s["institution"] == "BMKG"]
    assert len(bmkg) == 2
    for s in bmkg:
        assert "attribution" in s["license_terms"].lower()

@pytest.mark.parametrize("leg", VERIFIED_LEGAL_ANCHORS)
def test_verified_legal_anchor_https(leg):
    assert leg["official_url"].startswith("https://")
    assert leg["effective_status"] == "Berlaku"

def test_reference_csv_files_exist(repo_root):
    assert (repo_root / "data/reference/official_sources_verified.csv").exists()
    assert (repo_root / "data/reference/verified_legal_anchors.csv").exists()
    df = pd.read_csv(repo_root / "data/reference/official_sources_verified.csv")
    assert len(df) == len(VERIFIED_OFFICIAL_SOURCES)
