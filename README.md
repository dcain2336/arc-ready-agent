# ARC Ready-Agent — working repo skeleton

Multi-agent disaster-readiness assistant for the Code for a Billion hackathon.
Stages: `monitor` (public hazard data) → `planner` (household plan) → `explainer` (dashboard/print view).

Free stack: Python stdlib + `requests` + the mesh's free model seats for generation steps.

## Layout
```
src/
  LICENSE            # MIT
  README.md          # user-facing docs for judges
  ready_agent/
    __init__.py
    monitor.py       # pulls public NWS alert data for a ZIP (alerts.weather.gov)
    planner.py       # builds the household preparedness plan
    explainer.py     # renders the plan (HTML dashboard + plain-text print view)
    agent.py         # orchestration: monitor -> planner -> explainer
  demo.py            # CLI demo: python demo.py --zip 28547
  tests/test_plan.py # smoke tests
```

## Build plan (before Nov 15)
1. Flesh out `monitor.py` with the NWS alerts API (https://api.weather.gov/alerts/active?point=lat,lon) + FEMA open data.
2. Planner agent prompt templates targeting household composition inputs.
3. Explainer HTML dashboard (Cloudflare Pages deploy, same path as ARC dashboard).
4. Push repo to Code for India's GitHub org (submit flow), open-source MIT.

## Next action
Continue the build incrementally in later pipeline runs; the concept/writeup/SUBMIT.md are staged now.
