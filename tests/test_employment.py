import pandas as pd
import pytest
from carye_acij_ew_fclpea.constants import YOUTH_OCCUPATIONS
from carye_acij_ew_fclpea.governance.guards import validate_paid_employment_role

def test_twelve_youth_occupations_represented(repo_root):
    df = pd.read_csv(repo_root / "data/synthetic/youth_climate_employment_profiles.csv")
    assert set(df["occupation"]) == set(YOUTH_OCCUPATIONS)
    assert (df["is_unpaid_volunteer"] == False).all()
    assert (df["monthly_remuneration_idr"] > 0).all()
    assert df["osh_protection_included"].all()

@pytest.mark.parametrize("role,expected", [
    ({"monthly_remuneration_idr": 3000000, "lawful_payment_source": "apbd", "is_unpaid_volunteer": False, "verified_demand_flag": True}, True),
    ({"monthly_remuneration_idr": 0, "lawful_payment_source": "none", "is_unpaid_volunteer": True, "verified_demand_flag": True}, False),
    ({"monthly_remuneration_idr": 2500000, "lawful_payment_source": "", "is_unpaid_volunteer": False, "verified_demand_flag": True}, False),
])
def test_paid_employment_validator(role, expected):
    ok, _ = validate_paid_employment_role(role)
    assert ok is expected
