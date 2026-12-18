# Deployment & Handover Runbook — Dell Precision 7540

**Agent:** `CARYE-ACIJ-EW-FCLPEA v1.0` (Micro-Agent 62) | **Status:** Synthetic Pilot Staged (No External Push)

## 1. Local Extraction & Verification (CPU-Only)
```bash
unzip CARYE-ACIJ-EW-FCLPEA-v1.0-phase4-staged.zip -d ~/JPAIS/projects/
cd ~/JPAIS/projects/CARYE-ACIJ-EW-FCLPEA
source ~/JPAIS/venv/bin/activate  # or create a dedicated venv with explicit approval
pytest -q
```

## 2. Optional Private Kaggle Upload (Requires Explicit Human Approval)
Verify `data/manifests/dataset-metadata.json` keeps `"isPrivate": true` before running any upload command.

## 3. Reconciliation Against Local JPAIS Agents
- Reconcile `data/reference/jpais_integration_contracts.csv` against local `Agents 21, 23, 24, 54-61` and the master Excel workbook.
- Keep **Agent 24** as parent disaster-risk owner and **Agent 61** as insurance/parametric claims owner.
- Keep **Qdrant/Neo4j** strictly optional and within existing free/local instances.

## 4. Mandatory Lock Gates
- Do **not** issue real weather warnings or impersonate BMKG, BNPB, or BPBD.
- Do **not** contact communities, recruit observers, or publish live data without human sign-off.
