# Day 35 - Hybrid Networking

## Site-to-Site VPN
- Encrypted IPsec tunnels over the internet; 2 tunnels for redundancy.
- Quick (days) and low cost; classic backup for Direct Connect.

## Direct Connect (DX)
- Dedicated private line; consistent bandwidth and latency; takes weeks.
- NOT encrypted by default -> IPsec VPN over DX or MACsec.
- DX Gateway: one DX -> VPCs in multiple Regions.
- Max resilience: 2 DX connections at 2 different DX locations.

## Other
- Transit Gateway + one VPN -> many VPCs.
- Global Accelerator: 2 static anycast IPs, TCP/UDP, AWS backbone, fast regional failover.
- CloudFront: HTTP(S) edge caching.

## Security angle
Private is not the same as encrypted: Direct Connect needs IPsec or MACsec
when compliance requires encryption in transit.
