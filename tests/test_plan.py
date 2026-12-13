"""Smoke tests for the Ready-Agent pipeline (offline)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from ready_agent.agent import run
from ready_agent.planner import build_plan


def test_plan_offline():
    alerts = [{"event": "Tornado Warning", "headline": "Tornado Warning issued"}]
    plan = build_plan("28547", {"adults": 2, "children": 2, "pets": 1}, alerts)
    assert "1 active alert(s)" in plan["risk_summary"]
    assert len(plan["kit_72h"]) >= 8
    assert any("4 gallons" in k for k in plan["kit_72h"])


def test_run_end_to_end_offline():
    result = run("28547", {"adults": 1}, use_live_data=False)
    assert "No active alerts" in result["plan"]["risk_summary"]
    assert "28547" in result["text"]
    assert "<html>" in result["html"]




def test_severe_tornado_adds_shelter_steps():
    alerts = [{"event": "Tornado Warning", "severity": "Severe"}]
    plan = build_plan("28547", {"adults": 2}, alerts)
    assert len(plan["alert_actions"]) == 1
    steps = " ".join(plan["alert_actions"][0]["actions"]).lower()
    assert "lowest floor" in steps and "interior room" in steps


def test_minor_alert_adds_no_actions():
    alerts = [{"event": "Tornado Warning", "severity": "Minor"}]
    plan = build_plan("28547", {"adults": 2}, alerts)
    assert plan["alert_actions"] == []


def test_unknown_zip_raises():
    try:
        run("99999", {"adults": 1}, use_live_data=False)
    except ValueError as exc:
        assert "99999" in str(exc) and "28547" in str(exc)
    else:
        raise AssertionError("unknown ZIP must raise ValueError")


def test_zip_table_has_20_entries():
    from ready_agent.monitor import ZIP_LATLON
    assert len(ZIP_LATLON) == 20
    lat, lon = ZIP_LATLON["96801"]
    assert 21.0 < lat < 21.6 and -158.1 < lon < -157.6  # Honolulu, not mid-Pacific


if __name__ == "__main__":
    test_plan_offline()
    test_run_end_to_end_offline()
    test_severe_tornado_adds_shelter_steps()
    test_minor_alert_adds_no_actions()
    test_unknown_zip_raises()
    test_zip_table_has_20_entries()
    print("all smoke tests passed")
