"""Regenerate demo-site/ from offline runs: index + one plan page per ZIP."""
import html
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ready_agent.agent import run
from ready_agent.monitor import supported_zips

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "demo-site")
HOUSEHOLD = {"adults": 2, "children": 2, "pets": 1, "elders": 0}


def main():
    os.makedirs(OUT, exist_ok=True)
    links = []
    for z in supported_zips():
        result = run(z, HOUSEHOLD, use_live_data=False)
        with open(os.path.join(OUT, f"plan-{z}.html"), "w") as f:
            f.write(result["html"])
        links.append(f'<li><a href="plan-{z}.html">{z}</a></li>')
    seeded = run("28547", HOUSEHOLD, use_live_data=False,
                 seeded_alerts=[{"event": "Tornado Warning", "severity": "Severe",
                                 "headline": "Tornado Warning (seeded demo data)"}])
    with open(os.path.join(OUT, "plan-tornado-demo.html"), "w") as f:
        f.write(seeded["html"])
    index = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>ARC Ready-Agent</title>
<style>body{{font-family:system-ui;max-width:720px;margin:2em auto;padding:0 1em}}
li{{margin:.4em 0}}</style></head><body>
<h1>ARC Ready-Agent</h1>
<p>A household disaster-readiness plan from any of 20 US ZIPs — three small
agents (monitor, planner, explainer), one plain-language checklist.
Python standard library only, free NWS alert data, $0 to run.</p>
<p><strong>Start here:</strong> <a href="plan-tornado-demo.html">plan with a
seeded Severe Tornado Warning</a> — shows the alert-specific actions the
planner adds when a serious alert is active.</p>
<h2>Sample plans by ZIP (2 adults, 2 kids, 1 pet; offline data)</h2>
<ul>{''.join(links)}</ul>
<p>Source: <a href="https://github.com/dcain2336/arc-ready-agent">github.com/dcain2336/arc-ready-agent</a>.
Built for Code for a Billion (Nov 2026); extended Dec 2026 for Arbiter Hacks V1.</p>
</body></html>"""
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(index)
    print(f"wrote {len(links) + 2} pages to {OUT}")


if __name__ == "__main__":
    main()
