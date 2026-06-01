"""Anomaly detection tool interface."""

from __future__ import annotations

TOOL_DESCRIPTION = "Detect anomalies in numeric series using simple z-score heuristics."


def detect_anomalies(values: list[float], threshold: float = 3.0) -> list[int]:
    """Return indexes flagged as anomalies by z-score threshold."""
    # Sprint 3: TODO implement z-score anomaly detection.
    raise NotImplementedError("Sprint 3: anomaly detector not implemented yet.")
