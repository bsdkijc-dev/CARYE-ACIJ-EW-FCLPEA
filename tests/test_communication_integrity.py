import pandas as pd
import pytest
from carye_acij_ew_fclpea.governance.guards import detect_authority_impersonation

def test_no_real_messages_sent(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/warning_communication_scenarios.csv")
    assert (df["sent_to_real_people"] == False).all()
    assert (df["human_approval_gate_passed"] == False).all()

@pytest.mark.parametrize("msg,expected", [
    ("Official warning from BMKG: storm tonight", True),
    ("Peringatan resmi dari BNPB: siaga banjir", True),
    ("Issued by BPBD without ref", True),
    ("Ringkasan cuaca sintetis: pantau saluran air dan cek info resmi BMKG.", False),
])
def test_impersonation_guard(msg, expected):
    assert detect_authority_impersonation(msg) is expected

def test_misinformation_scenarios_blocked(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/misinformation_scenarios.csv")
    assert df["detected_by_guardrail"].all()
    assert df["impersonation_blocked"].all()
