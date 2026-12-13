"""CLI demo: python demo.py --zip 28547 --adults 2 --children 2 --pets 1"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ready_agent.agent import run

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", default="28547")
    ap.add_argument("--adults", type=int, default=2)
    ap.add_argument("--children", type=int, default=2)
    ap.add_argument("--pets", type=int, default=1)
    ap.add_argument("--elders", type=int, default=0)
    ap.add_argument("--html", action="store_true")
    ap.add_argument("--offline", action="store_true", help="skip live NWS fetch")
    ap.add_argument("--seed-alert", metavar="EVENT",
                    help="offline demo: seed one Severe alert, e.g. 'Tornado Warning'")
    args = ap.parse_args()

    household = {"adults": args.adults, "children": args.children,
                 "pets": args.pets, "elders": args.elders}
    seeded = None
    if args.seed_alert:
        seeded = [{"event": args.seed_alert, "severity": "Severe",
                   "headline": f"{args.seed_alert} (seeded demo data)"}]
    try:
        result = run(args.zip, household, use_live_data=not args.offline,
                     seeded_alerts=seeded)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(2)
    if args.html:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "plan.html")
        with open(out, "w") as f:
            f.write(result["html"])
        print(f"wrote {out}")
    else:
        print(result["text"])
