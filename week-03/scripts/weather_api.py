#!/usr/bin/env python3
"""Day 18: Call a public weather API, print a summary, and save the JSON response."""

import json
from datetime import datetime

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
OUTPUT_FILE = "week-03/data/weather.json"

# New York City coordinates
params = {
    "latitude": 40.71,
    "longitude": -74.01,
    "current": "temperature_2m,wind_speed_10m",
    "timezone": "America/New_York",
}

# 1. Call the API
try:
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as error:
    print(f"API call failed: {error}")
    raise SystemExit(1)

print(f"Status code: {response.status_code}")

# 2. Parse the JSON
data = response.json()
current = data["current"]
units = data["current_units"]

print(f"Time:        {current['time']}")
print(f"Temperature: {current['temperature_2m']} {units['temperature_2m']}")
print(f"Wind speed:  {current['wind_speed_10m']} {units['wind_speed_10m']}")

# 3. Save the result with a timestamp
result = {
    "fetched_at": datetime.now().isoformat(timespec="seconds"),
    "location": "New York",
    "current": current,
    "units": units,
}
with open(OUTPUT_FILE, "w") as f:
    json.dump(result, f, indent=2)

print(f"\nSaved to {OUTPUT_FILE}")
