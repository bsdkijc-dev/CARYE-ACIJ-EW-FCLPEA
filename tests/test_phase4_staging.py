import json

def test_kaggle_metadata_is_private(repo_root):
    meta = json.loads((repo_root / "data/manifests/dataset-metadata.json").read_text(encoding="utf-8"))
    assert meta["isPrivate"] is True
    assert "synthetic" in meta["id"].lower()

def test_ci_workflow_exists(repo_root):
    wf = (repo_root / ".github/workflows/ci.yml").read_text(encoding="utf-8")
    assert "pytest -q" in wf

def test_handover_runbook_exists(repo_root):
    doc = (repo_root / "docs/deployment_handover_dell_7540.md").read_text(encoding="utf-8")
    assert "Dell Precision 7540" in doc
    assert "BMKG" in doc
