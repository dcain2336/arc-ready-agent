"""Monitor agent: pulls live public hazard alerts for a lat/lon (NWS alerts API, free, no key)."""
from __future__ import annotations

import json
import urllib.request

NWS_ALERTS_URL = "https://api.weather.gov/alerts/active"
UA = {"User-Agent": "ARC-ReadyAgent/0.1 (code-for-a-billion entry; contact: hackathon entry)"}


def _get(url: str) -> dict:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_alerts(lat: float, lon: float) -> list[dict]:
    """Return active NWS alerts near the point, normalized to a small schema."""
    data = _get(f"{NWS_ALERTS_URL}?point={lat},{lon}")
    out = []
    for f in data.get("features", []):
        p = f.get("properties", {})
        out.append({
            "event": p.get("event"),
            "headline": p.get("headline"),
            "severity": p.get("severity"),
            "certainty": p.get("certainty"),
            "urgency": p.get("urgency"),
            "instruction": p.get("instruction"),
            "effective": p.get("effective"),
            "expires": p.get("expires"),
            "sender": p.get("senderName"),
        })
    return out


# ZIP -> approximate centroid lookup (US only; expand before submission)
ZIP_LATLON = {
    "28547": (34.744, -77.353),  # Hubert, NC (Camp Lejeune area)
    "23320": (37.765, -77.449),  # Richmond, VA
    "92649": (33.617, -117.929),  # Huntington Beach, CA
}


def alerts_for_zip(zip_code: str) -> dict:
    if zip_code not in ZIP_LATLON:
        return {"zip": zip_code, "error": "ZIP not in demo lookup table"}
    lat, lon = ZIP_LATLON[zip_code]
    return {"zip": zip_code, "alerts": fetch_alerts(lat, lon)}
