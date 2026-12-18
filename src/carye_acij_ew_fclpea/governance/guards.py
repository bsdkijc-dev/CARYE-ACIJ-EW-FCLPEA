"""Integrity, authority-boundary, privacy, anti-impersonation, and zero-cost guardrails."""

from __future__ import annotations

import re
from typing import Any, Mapping

from ..constants import INTERNAL_WARNING_STATES, PROTECTED_AUTHORITIES

REQUIRED_PROVENANCE_KEYS = (
    "record_id",
    "data_origin",
    "synthetic_flag",
    "created_at",
    "schema_version",
    "provenance_status",
)

PROHIBITED_PII_KEYS = (
    "nik",
    "ktp",
    "phone_number",
    "email",
    "home_address",
    "exact_gps",
    "latitude_exact",
    "longitude_exact",
)

SENSATIONAL_TERMS = (
    "catastrophe imminent",
    "total destruction guaranteed",
    "panic immediately",
    "certain death",
    "apocalyptic storm",
    "pasti hancur total",
    "bencana pasti terjadi",
)


def validate_provenance_record(record: Mapping[str, Any]) -> tuple[bool, list[str]]:
    """Verify mandatory provenance keys on every climate/scenario record."""
    missing = [k for k in REQUIRED_PROVENANCE_KEYS if k not in record or record[k] in (None, "")]
    errors = [f"Missing required provenance key: {k}" for k in missing]
    if record.get("synthetic_flag") is True and record.get("data_origin") != "SYNTHETIC_PILOT":
        errors.append("synthetic_flag=True must have data_origin='SYNTHETIC_PILOT'")
    return (len(errors) == 0, errors)


def validate_no_pii_or_exact_geo(record: Mapping[str, Any]) -> tuple[bool, list[str]]:
    """Enforce aggregate-only data dignity and reject prohibited PII/exact geolocation keys."""
    hits = [k for k in PROHIBITED_PII_KEYS if k in record and record[k] not in (None, "")]
    return (len(hits) == 0, [f"Prohibited PII/geolocation field present: {k}" for k in hits])


def check_warning_state_authority(state: str, official_warning_ref: str | None, human_approved: bool) -> dict[str, Any]:
    """Enforce three-state internal warning governance and non-impersonation."""
    if state not in INTERNAL_WARNING_STATES:
        return {"allowed": False, "reason": f"Invalid internal state: {state}"}
    if state == "OFFICIAL_WARNING_REFERENCE":
        if not official_warning_ref:
            return {
                "allowed": False,
                "reason": "State 3 (OFFICIAL_WARNING_REFERENCE) requires a verified official warning reference.",
            }
        if not human_approved:
            return {
                "allowed": False,
                "reason": "Human/authority approval gate is mandatory before referencing an official warning.",
            }
    return {"allowed": True, "reason": "Passed authority-boundary gate."}


def detect_authority_impersonation(message: str, is_official_reproduction: bool = False) -> bool:
    """Flag unauthorized messages claiming to be issued directly by BMKG, BNPB, or BPBD."""
    upper = message.upper()
    if is_official_reproduction:
        return False
    for auth in PROTECTED_AUTHORITIES:
        patterns = (
            rf"\bOFFICIAL WARNING FROM {auth}\b",
            rf"\bPERINGATAN RESMI DARI {auth}\b",
            rf"\bISSUED BY {auth}\b",
            rf"\bDIKELUARKAN OLEH {auth}\b",
        )
        if any(re.search(p, upper) for p in patterns):
            return True
    return False


def detect_sensational_language(message: str) -> list[str]:
    """Detect panic-inducing or certainty-inflating phrases."""
    lower = message.lower()
    return [term for term in SENSATIONAL_TERMS if term in lower]


def check_zero_cost_compliance(stack_items: list[dict[str, Any]]) -> dict[str, Any]:
    """Verify every proposed dependency has zero incremental cost and no paid auto-trial."""
    violations = []
    for item in stack_items:
        if float(item.get("monthly_cost_usd", 0.0)) > 0:
            violations.append(f"Paid item rejected: {item.get('name')}")
        if bool(item.get("auto_converting_trial", False)):
            violations.append(f"Auto-converting trial rejected: {item.get('name')}")
    return {"compliant": len(violations) == 0, "violations": violations}


def validate_paid_employment_role(role: Mapping[str, Any]) -> tuple[bool, list[str]]:
    """Reject disguised unpaid volunteering or certificate-only claims counted as jobs."""
    errors = []
    remuneration = float(role.get("monthly_remuneration_idr", 0.0))
    if bool(role.get("is_unpaid_volunteer", False)):
        errors.append("Unpaid volunteering cannot be classified as paid youth employment.")
    if remuneration <= 0:
        errors.append("Paid role must specify positive monthly_remuneration_idr.")
    if not role.get("lawful_payment_source"):
        errors.append("Paid role requires a lawful_payment_source.")
    if not role.get("verified_demand_flag", False) and not role.get("synthetic_flag", False):
        errors.append("Non-synthetic role requires verified employer demand.")
    return (len(errors) == 0, errors)
