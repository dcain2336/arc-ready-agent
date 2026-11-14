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
        "sources": [
            "NWS Alerts API (alerts.weather.gov) — live feed",
            "Ready.gov 72-hour kit guidance — baseline checklist",
        ],
    }
    return plan
