import json

def test_nine_notebooks_valid_nbformat(repo_root):
    nbs = sorted((repo_root / "notebooks").glob("*.ipynb"))
    assert len(nbs) == 9
    for nb in nbs:
        data = json.loads(nb.read_text(encoding="utf-8"))
        assert data["nbformat"] == 4
        assert len(data["cells"]) >= 2

def test_four_figures_exist(repo_root):
    figs = sorted((repo_root / "reports/evaluation/figures").glob("*.png"))
    assert len(figs) == 4
    for f in figs:
        assert f.stat().st_size > 10_000

def test_portal_exists_and_contains_disclaimer(repo_root):
    html = (repo_root / "docs/index.html").read_text(encoding="utf-8")
    assert "SYNTHETIC_PILOT" in html
    assert "BMKG" in html
    assert "zero" in html.lower()
