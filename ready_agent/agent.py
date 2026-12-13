"""Orchestration: monitor -> planner -> explainer."""
from __future__ import annotations

from .explainer import render_html, render_text
from .monitor import alerts_for_zip, latlon_for_zip
from .planner import build_plan


def run(zip_code: str, household: dict, use_live_data: bool = True,
        seeded_alerts: list[dict] | None = None) -> dict:
    latlon_for_zip(zip_code)  # loud ValueError on unknown ZIP, even offline
    if seeded_alerts is not None:
        alerts = seeded_alerts
    elif use_live_data:
        res = alerts_for_zip(zip_code)
        alerts = res.get("alerts", [])
    else:
        alerts = []
    plan = build_plan(zip_code, household, alerts)
    return {
        "plan": plan,
        "text": render_text(plan),
        "html": render_html(plan),
    }
