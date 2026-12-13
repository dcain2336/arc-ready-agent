"""Planner agent: builds a household disaster-preparedness plan from alert data.

Heuristic baseline is fully deterministic (works offline, no LLM needed).
An LLM pass can be layered on for narrative quality; every generated claim
must cite its data source (anti-hallucination rule for judges).
"""
from __future__ import annotations

BASE_KIT = [
    "1 gallon of water per person per day (3 days)",
    "3-day supply of non-perishable food",
    "Flashlight + extra batteries",
    "First-aid kit",
    "Medications (7-day supply)",
    "Battery or hand-crank radio",
    "Important documents in a waterproof bag",
    "Phone chargers / battery bank",
]

EVAC_CHECKLIST = [
    "Fuel up the car (keep tank above half)",
    "Know 2 evacuation routes from your neighborhood",
    "Charge all devices and battery banks",
    "Secure outdoor items",
    "Know your shelter location (FEMA app / local EM office)",
    "Tell an out-of-town contact your plan",
]

# Alert-specific actions, added only for Severe/Extreme alerts.
# Wording follows NWS/Ready.gov public guidance for each event type.
ALERT_ACTIONS = {
    "Tornado Warning": [
        "Go to the lowest floor, smallest interior room, away from windows",
        "Cover your head and neck; wear sturdy shoes",
        "Do not shelter in a vehicle or under a highway overpass",
    ],
    "Flash Flood Warning": [
        "Move valuables and electronics to the highest floor now",
        "Never drive or walk through flooded roads — turn around",
        "Be ready to move to higher ground if water rises",
    ],
    "Flood Warning": [
        "Move valuables and electronics to the highest floor now",
        "Never drive or walk through flooded roads — turn around",
        "Be ready to move to higher ground if water rises",
    ],
    "Hurricane Warning": [
        "Finish boarding windows and securing outdoor items today",
        "Know your evacuation zone and leave early if ordered — roads flood first",
        "Fill bathtubs and containers with water before the storm",
    ],
    "Extreme Heat Warning": [
        "Know your nearest cooling center and its hours",
        "Add extra water to the kit; check on elders and neighbors twice a day",
        "Never leave children or pets in a parked car",
    ],
    "Winter Storm Warning": [
        "Let faucets drip and open cabinet doors to protect pipes",
        "Plan to stay off the roads; keep heat source and blankets ready",
        "Charge devices now in case power fails",
    ],
}

ACTION_SEVERITIES = {"Severe", "Extreme"}


def alert_actions_for(alerts: list[dict]) -> list[dict]:
    """Return [{event, severity, actions}] for Severe/Extreme alerts we cover."""
    out = []
    for a in alerts:
        event = a.get("event")
        if event in ALERT_ACTIONS and a.get("severity") in ACTION_SEVERITIES:
            out.append({"event": event, "severity": a["severity"],
                        "actions": list(ALERT_ACTIONS[event])})
    return out


def build_plan(zip_code: str, household: dict, alerts: list[dict]) -> dict:
    """household: {adults, children, pets, elders, medical_notes?}"""
    kit = list(BASE_KIT)
    adults = household.get("adults", 2)
    children = household.get("children", 0)
    kit[0] = f"{adults + children} gallons of water per day (3 days) for {adults} adults + {children} kids"

    notes = []
    if household.get("pets"):
        notes.append(f"Pack {household['pets']} day(s) of pet food + carrier for each pet.")
    if household.get("elders"):
        notes.append("Include mobility aids, glasses, hearing-aid batteries for elders in the household.")
    if household.get("medical_notes"):
        notes.append(f"Medical note: {household['medical_notes']}")

    active = [a for a in alerts if a.get("event")]
    risk_summary = (
        f"{len(active)} active alert(s) for {zip_code}."
        if active else f"No active alerts for {zip_code} right now — preparedness plans still apply."
    )

    plan = {
        "zip": zip_code,
        "household": household,
        "risk_summary": risk_summary,
        "kit_72h": kit,
        "evacuation_checklist": EVAC_CHECKLIST,
        "notes": notes,
        "alert_actions": alert_actions_for(alerts),
        "sources": [
            "NWS Alerts API (alerts.weather.gov) — live feed",
            "Ready.gov 72-hour kit guidance — baseline checklist",
        ],
    }
    return plan
