# ARC Ready-Agent

A household disaster-readiness plan from any of 20 US ZIPs — three small
agents, one plain-language checklist.

- **Monitor** (`ready_agent/monitor.py`) pulls live alerts from the free
  NWS alerts API (api.weather.gov, no key).
- **Planner** (`ready_agent/planner.py`) builds a 72-hour kit scaled to
  household size, an evacuation checklist, and — when a Severe or Extreme
  alert is active — alert-specific actions: shelter-in-place steps for a
  tornado warning, "never drive through flooded roads" for a flood
  warning, and so on for hurricane, extreme heat, and winter storm.
- **Explainer** (`ready_agent/explainer.py`) renders the plan as an HTML
  dashboard and a printable plain-text checklist. Every claim cites its
  source (NWS, Ready.gov).

Python 3 standard library only. No paid APIs, no keys, $0 to run.

Live demo: https://arc-ready-agent.pages.dev/

## Quick Start

```bash
git clone https://github.com/dcain2336/arc-ready-agent
cd arc-ready-agent
python3 tests/test_plan.py
python3 demo.py --zip 28547 --offline
```

See the alert actions with seeded demo data (no network needed):

```bash
python3 demo.py --zip 28547 --offline --seed-alert "Tornado Warning"
```

Live alerts for a supported ZIP:

```bash
python3 demo.py --zip 33101
python3 demo.py --zip 33101 --html   # writes plan.html
```

Options: `--adults`, `--children`, `--pets`, `--elders` scale the kit.
An unsupported ZIP fails loudly and lists the 20 supported ZIPs — it
never builds a plan that claims an area is clear when it has no data.

## Supported ZIPs

02108 Boston · 10001 New York · 20001 Washington DC · 22193 Woodbridge VA ·
22204 Arlington VA · 23320 Chesapeake VA · 28546 Jacksonville NC ·
28547 Hubert/Camp Lejeune NC · 30301 Atlanta · 33101 Miami ·
60601 Chicago · 73301 Austin · 77001 Houston · 80201 Denver ·
85001 Phoenix · 90210 Beverly Hills · 92649 Huntington Beach ·
96801 Honolulu · 98101 Seattle · 99501 Anchorage

Coordinates verified 2026-12-13 against Zippopotam, with Honolulu
corrected by an NWS point lookup.

## Limitations

1. **Only 20 ZIPs are supported.** Fix: look up any ZIP with the free
   Census geocoder instead of a fixed table.
2. **No live shelter data.** The plan says "know your shelter location"
   but cannot name one. Fix: FEMA open-data shelter lookup in the planner.
3. **Alert text passes through from NWS** at its original reading level.
   Fix: a plain-language rewrite pass that keeps source citations.
4. **The plan is a checklist, not a live evacuation router.** Fix: route
   and traffic data from public feeds, checked at plan time.

## Lineage

Built for Code for a Billion (Nov 15, 2026, issue #165); extended
Dec 2026 for Arbiter Hacks V1 with severity-aware alert actions, a
3→20 ZIP table, and loud unknown-ZIP failure.

## License

MIT — see LICENSE.
