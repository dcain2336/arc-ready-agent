"""Orchestration: monitor -> planner -> explainer."""
from __future__ import annotations

from .explainer import render_html, render_text
from .monitor import alerts_for_zip
from .planner import build_plan


def run(zip_code: str, household: dict, use_live_data: bool = True) -> dict:
    if use_live_data:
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
