"""Forecast verification, binary warning skill scores, and drought/flood indicator helpers."""

from __future__ import annotations

import math
from typing import Sequence


def compute_continuous_metrics(observed: Sequence[float], forecast: Sequence[float]) -> dict[str, float]:
    """Compute MAE, RMSE, and Bias for continuous forecast vs observed series."""
    if len(observed) == 0 or len(observed) != len(forecast):
        raise ValueError("observed and forecast must be non-empty sequences of equal length.")
    n = len(observed)
    diffs = [f - o for o, f in zip(observed, forecast)]
    mae = sum(abs(d) for d in diffs) / n
    rmse = math.sqrt(sum(d * d for d in diffs) / n)
    bias = sum(diffs) / n
    return {"n": float(n), "mae": round(mae, 4), "rmse": round(rmse, 4), "bias": round(bias, 4)}


def compute_warning_contingency_metrics(hits: int, false_alarms: int, misses: int, correct_negatives: int) -> dict[str, float]:
    """Compute POD, FAR, Miss Rate, CSI, and Accuracy from contingency counts."""
    for val in (hits, false_alarms, misses, correct_negatives):
        if val < 0:
            raise ValueError("Contingency counts must be non-negative.")
    total = hits + false_alarms + misses + correct_negatives
    if total == 0:
        raise ValueError("Total contingency count must be > 0.")
    pod = hits / (hits + misses) if (hits + misses) > 0 else 0.0
    far = false_alarms / (hits + false_alarms) if (hits + false_alarms) > 0 else 0.0
    miss_rate = misses / (hits + misses) if (hits + misses) > 0 else 0.0
    csi = hits / (hits + false_alarms + misses) if (hits + false_alarms + misses) > 0 else 0.0
    accuracy = (hits + correct_negatives) / total
    return {
        "pod": round(pod, 4),
        "false_alarm_rate": round(far, 4),
        "miss_rate": round(miss_rate, 4),
        "csi": round(csi, 4),
        "accuracy": round(accuracy, 4),
    }


def compute_consecutive_dry_days(daily_rainfall_mm: Sequence[float], dry_threshold_mm: float = 1.0) -> int:
    """Return the longest consecutive dry-day spell in a daily rainfall sequence."""
    longest = 0
    current = 0
    for val in daily_rainfall_mm:
        if val < dry_threshold_mm:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


def classify_rainfall_deficit_pct(observed_mm: float, normal_mm: float) -> str:
    """Classify rainfall deficit percentage relative to reference normal."""
    if normal_mm <= 0:
        raise ValueError("normal_mm must be positive.")
    pct = (observed_mm - normal_mm) / normal_mm * 100.0
    if pct >= -15.0:
        return "NORMAL_MONITORING"
    if pct >= -40.0:
        return "PREPAREDNESS_ATTENTION"
    return "DEFICIT_HIGH_CHECK_OFFICIAL_BULLETIN"


def check_freshness_hours(age_hours: float, max_allowed_hours: float = 24.0) -> bool:
    """Return True if a climate record is within its allowed freshness window."""
    if age_hours < 0 or max_allowed_hours <= 0:
        raise ValueError("age_hours must be >= 0 and max_allowed_hours must be > 0.")
    return age_hours <= max_allowed_hours
