import os

import requests

API_KEY = os.getenv("OPENCAGE_API_KEY", "demo")

STATE_ALIASES = {
    "NSW": "NEW SOUTH WALES",
    "VIC": "VICTORIA",
    "QLD": "QUEENSLAND",
    "SA": "SOUTH AUSTRALIA",
    "WA": "WESTERN AUSTRALIA",
    "TAS": "TASMANIA",
    "NT": "NORTHERN TERRITORY",
    "ACT": "AUSTRALIAN CAPITAL TERRITORY",
}


def get_coordinates(address, expected_locality=None, expected_state=None, expected_postcode=None):
    try:
        response = requests.get(
            "https://api.opencagedata.com/geocode/v1/json",
            params={
                "q": address,
                "key": API_KEY,
                "limit": 1,
                "countrycode": "au",
                "no_annotations": 1,
            },
            timeout=20,
        )

        data = response.json()
        if not data.get("results"):
            return None

        result = data["results"][0]
        components = result.get("components", {})

        if components.get("country_code", "").lower() != "au":
            return None

        if expected_postcode:
            actual_postcode = str(components.get("postcode", "")).strip()
            if actual_postcode and actual_postcode != str(expected_postcode).strip():
                return None

        if expected_state:
            actual_state = str(components.get("state_code") or components.get("state") or "").strip().upper()
            expected_state = str(expected_state).strip().upper()
            expected_full_state = STATE_ALIASES.get(expected_state, expected_state)
            if actual_state and actual_state not in {expected_state, expected_full_state}:
                return None

        if expected_locality:
            actual_locality = _extract_locality(components)
            expected_locality = str(expected_locality).strip().upper()
            if actual_locality and actual_locality != expected_locality:
                return None

        geometry = result.get("geometry", {})
        if "lat" in geometry and "lng" in geometry:
            return geometry["lat"], geometry["lng"]
    except Exception:
        pass

    return None


def _extract_locality(components):
    for key in ("city", "town", "village", "suburb", "hamlet", "county"):
        value = components.get(key)
        if value:
            return str(value).strip().upper()
    return ""
