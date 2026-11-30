#!/usr/bin/env python3
"""Day 15: Python basics - variables, lists, dicts, if, for, functions."""

servers = [
    {"name": "web-1", "ip": "10.0.1.5", "disk": 45},
    {"name": "web-2", "ip": "10.0.1.6", "disk": 83},
    {"name": "db-1", "ip": "10.0.2.10", "disk": 92},
    {"name": "app-1", "ip": "10.0.3.7", "disk": 79},
]


def disk_status(usage, warn=80, crit=90):
    """Return a status label for a disk usage percentage."""
    if usage >= crit:
        return "CRITICAL"
    elif usage >= warn:
        return "WARNING"
    return "OK"


print(f"Checking {len(servers)} servers...\n")

for server in servers:
    status = disk_status(server["disk"])
    print(f"{server['name']:<6} {server['ip']:<10} disk {server['disk']}% -> {status}")
