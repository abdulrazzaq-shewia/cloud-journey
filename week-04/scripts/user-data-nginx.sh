#!/bin/bash
# Day 25 - EC2 user data: install Nginx and show instance info (runs once at first boot)
dnf install -y nginx

# Read instance metadata with IMDSv2 (token first)
TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 300")
INSTANCE_ID=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" \
  http://169.254.169.254/latest/meta-data/instance-id)
AZ=$(curl -s -H "X-aws-ec2-metadata-token: $TOKEN" \
  http://169.254.169.254/latest/meta-data/placement/availability-zone)

cat > /usr/share/nginx/html/index.html << HTML
<h1>Hello from Abdulrazzaq's first EC2 server</h1>
<p>Instance: $INSTANCE_ID</p>
<p>Availability Zone: $AZ</p>
<p>Installed automatically with EC2 user data.</p>
HTML

systemctl enable --now nginx
