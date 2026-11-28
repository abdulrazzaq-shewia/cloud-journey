#!/bin/bash
# Week 2 review: network health report
SITES="google.com github.com aws.amazon.com example.com fake-site-12345.com"

echo "===== Network health report: $(date '+%Y-%m-%d %H:%M') ====="
echo "My IP: $(hostname -I | awk '{print $1}')"
echo

for SITE in $SITES; do
    IP=$(dig "$SITE" A +short | tail -1)
    CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "https://$SITE")

    if [ "$CODE" -ge 200 ] && [ "$CODE" -lt 400 ]; then
        STATUS="🟢 HEALTHY"
    else
        STATUS="🔴 PROBLEM"
    fi

    echo "$SITE"
    echo "   IP:     $IP"
    echo "   HTTP:   $CODE"
    echo "   Status: $STATUS"
done
echo "=========================================================="
