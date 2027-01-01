"""Transparent 20-scenario synthetic policy simulation runner (explicitly NOT empirical)."""

from __future__ import annotations

from ..constants import CREATED_AT_ISO, POLICY_SCENARIOS, SCHEMA_VERSION


def run_policy_simulations() -> list[dict]:
    """Generate deterministic, transparent synthetic comparisons across all 20 scenarios."""
    rows = []
    for sid, title, category, annual_cost_idr in POLICY_SCENARIOS:
        base_reach = 0.18 if sid == 1 else (0.31 if sid == 2 else min(0.95, 0.42 + sid * 0.024))
        vuln_reach = max(0.08, base_reach - (0.14 if sid in (1, 2) else 0.04 if sid < 16 else 0.01))
        lead_time_h = 0 if sid == 1 else (6 if sid == 2 else min(72, 12 + sid * 2.5))
        paid_jobs = 0 if sid <= 2 else (12 if sid == 17 else (8 if sid == 20 else (4 if sid >= 16 else 2)))
        loss_avoided_pct = 0.0 if sid == 1 else round(min(48.0, 4.0 + sid * 1.9), 1)
        rows.append(
            {
                "scenario_id": f"SCN-{sid:02d}",
                "scenario_number": sid,
                "title": title,
                "category": category,
                "data_origin": "SYNTHETIC_PILOT",
                "synthetic_flag": True,
                "created_at": CREATED_AT_ISO,
                "schema_version": SCHEMA_VERSION,
                "provenance_status": "SIMULATED_ASSUMPTION_ONLY",
                "simulated_annual_cost_idr": annual_cost_idr,
                "simulated_last_mile_reach_pct": round(base_reach * 100, 1),
                "simulated_vulnerable_group_reach_pct": round(vuln_reach * 100, 1),
                "simulated_lead_time_hours": round(lead_time_h, 1),
                "simulated_paid_youth_roles": paid_jobs,
                "simulated_loss_avoided_pct": loss_avoided_pct,
                "non_debt_first_recovery": sid in (19, 20),
                "causal_mechanism": f"Addresses structural barrier via {category} pathway (synthetic assumption).",
                "potential_exclusion_risk": (
                    "High exclusion of offline/low-literacy groups" if sid <= 2 else "Requires ongoing non-digital redundancy"
                ),
                "uncertainty_note": "Assumption, not a result: from scenario 3 on, outcomes rise by a fixed step with the scenario number and do not depend on cost. Not for policy use.",
            }
        )
    return rows
