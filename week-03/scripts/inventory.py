#!/usr/bin/env python3
"""Day 16: Read servers from JSON, check them, write a JSON report and a text log."""

import json
from datetime import datetime

INPUT_FILE = "week-03/data/servers.json"
REPORT_FILE = "week-03/data/report.json"
LOG_FILE = "week-03/data/inventory.log"


def disk_status(usage, warn=80, crit=90):
    """Return a status label for a disk usage percentage."""
    if usage >= crit:
        return "CRITICAL"
    elif usage >= warn:
        return "WARNING"
    return "OK"


# 1. Read the JSON file
try:
    with open(INPUT_FILE) as f:
        servers = json.load(f)
except FileNotFoundError:
    print(f"Error: {INPUT_FILE} not found. Run this from ~/projects/cloud-journey")
    raise SystemExit(1)

# 2. Check every server
report = []
for server in servers:
    if not server["running"]:
        status = "STOPPED"
    else:
        status = disk_status(server["disk"])
    report.append({"name": server["name"], "ip": server["ip"], "status": status})
    print(f"{server['name']:<6} {server['ip']:<10} -> {status}")

# 3. Write the JSON report (overwrite each time)
with open(REPORT_FILE, "w") as f:
    json.dump(report, f, indent=2)

# 4. Append one summary line to the log (keeps history)
problems = [r["name"] for r in report if r["status"] != "OK"]
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open(LOG_FILE, "a") as f:
    f.write(f"{now} checked={len(report)} problems={problems}\n")

print(f"\nReport saved to {REPORT_FILE}")
print(f"Log updated: {LOG_FILE}")
