import json
import pandas as pd
import pytest
from jsonschema import Draft202012Validator
from carye_acij_ew_fclpea.constants import DATASET_TARGETS
from carye_acij_ew_fclpea.governance.guards import validate_provenance_record

@pytest.mark.parametrize("name", sorted(DATASET_TARGETS.keys()))
def test_dataset_provenance_and_schema(repo_root, name):
    df = pd.read_csv(repo_root / f"data/synthetic/{name}.csv")
    assert len(df) == DATASET_TARGETS[name]
    schema = json.loads((repo_root / f"data/schemas/{name}.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    sample = df.iloc[0].to_dict()
    for k, v in list(sample.items()):
        if pd.isna(v):
            sample[k] = ""
    ok, errs = validate_provenance_record(sample)
    assert ok, errs
    validator.validate(sample)
