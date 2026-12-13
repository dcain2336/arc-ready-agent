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


# ZIP -> approximate centroid lookup (US only). Coordinates verified
# 2026-12-13 against Zippopotam; Honolulu corrected via NWS point lookup
# (Zippopotam returns 24.86,-168.02 for 96801, which is wrong).
ZIP_LATLON = {
    "28547": (34.6909, -77.3614),   # Hubert / Camp Lejeune, NC
    "28546": (34.7740, -77.3781),   # Jacksonville, NC
    "23320": (36.7352, -76.2384),   # Chesapeake, VA
    "22193": (38.6438, -77.3451),   # Woodbridge, VA
    "22204": (38.8590, -77.0997),   # Arlington, VA
    "92649": (33.7180, -118.0505),  # Huntington Beach, CA
    "90210": (34.0901, -118.4065),  # Beverly Hills, CA
    "10001": (40.7484, -73.9967),   # New York, NY
    "60601": (41.8858, -87.6181),   # Chicago, IL
    "77001": (29.8131, -95.3098),   # Houston, TX
    "33101": (25.7791, -80.1978),   # Miami, FL
    "30301": (33.8444, -84.4740),   # Atlanta, GA
    "98101": (47.6114, -122.3305),  # Seattle, WA
    "80201": (39.7263, -104.8568),  # Denver, CO
    "02108": (42.3576, -71.0684),   # Boston, MA
    "85001": (33.7040, -112.3518),  # Phoenix, AZ
    "96801": (21.3099, -157.8581),  # Honolulu, HI (NWS-verified)
    "99501": (61.2116, -149.8761),  # Anchorage, AK
    "73301": (30.3264, -97.7713),   # Austin, TX
    "20001": (38.9122, -77.0177),   # Washington, DC
}


def supported_zips() -> list[str]:
    return sorted(ZIP_LATLON)


def latlon_for_zip(zip_code: str) -> tuple[float, float]:
    """Return (lat, lon) or raise ValueError naming the supported ZIPs.

    Loud failure is deliberate: silently returning no alerts for an
    unknown ZIP would build a plan that claims the area is clear.
    """
    if zip_code not in ZIP_LATLON:
        raise ValueError(
            f"ZIP {zip_code} is not supported yet. "
            f"Supported ZIPs: {', '.join(supported_zips())}"
        )
    return ZIP_LATLON[zip_code]


def alerts_for_zip(zip_code: str) -> dict:
    lat, lon = latlon_for_zip(zip_code)  # raises ValueError if unknown
    return {"zip": zip_code, "alerts": fetch_alerts(lat, lon)}
