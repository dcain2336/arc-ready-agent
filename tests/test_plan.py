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


if __name__ == "__main__":
    test_plan_offline()
    test_run_end_to_end_offline()
    print("all smoke tests passed")
