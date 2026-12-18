import pytest
from carye_acij_ew_fclpea.evaluation.metrics import check_freshness_hours

@pytest.mark.parametrize("age,allowed,expected", [
    (0.0, 24.0, True),
    (12.0, 24.0, True),
    (24.0, 24.0, True),
    (24.1, 24.0, False),
    (72.0, 24.0, False),
])
def test_freshness_window(age, allowed, expected):
    assert check_freshness_hours(age, allowed) is expected

def test_freshness_rejects_negative():
    with pytest.raises(ValueError):
        check_freshness_hours(-1.0, 24.0)
