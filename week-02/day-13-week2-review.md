# Week 2 · Day 13 – Week 2 review: Networking + Bash

## Review project: network health report

Script: `scripts/health-report.sh`

For each site, it shows:
- the IP address (DNS lookup with `dig`)
- the HTTP status code (`curl`)
- a status: HEALTHY (code 200–399) or PROBLEM (400+ or 000)

| Status code | Meaning |
| --- | --- |
| 200–299 | Success |
| 300–399 | Redirect (still healthy) |
| 400–499 | Client error (e.g. 404 Not found) |
| 500–599 | Server error |
| 000 | No connection at all (wrong name, no network, or timeout) |

New tricks:

| Syntax | Meaning |
| --- | --- |
| `curl -s -o /dev/null -w "%{http_code}" <url>` | Print only the HTTP status code |
| `--max-time 5` | Give up after 5 seconds |
| `[ A ] && [ B ]` | Both conditions must be true (AND) |
| `-ge` | Greater than or equal |
| `# comment` | A note for humans; Bash ignores it |
| `sed -i 's/OLD/NEW/' file` | Find and replace text inside a file |

## What I learned in Week 2

| Day | Topic | Key skills |
| --- | --- | --- |
| 8 | IP addresses, CIDR, subnetting | `ip addr`, `ipcalc`, block size = 2^(32 − CIDR) |
| 9 | Subnetting drills, network tools | `ping`, `traceroute`, `dig`, `curl`, `ss` |
| 10 | DNS, HTTP/HTTPS, TLS, ports | DNS records, status codes, `/etc/hosts`, test web server |
| 11 | Bash scripting | variables, arguments, `if`, `for`, disk monitor |
| 12 | NAT, firewalls, load balancing, VPN, cron | `crontab -e`, cron schedule format |
| 13 | Review | network health report script |

## Link to AWS (coming in Phase 2)

| Week 2 concept | AWS service |
| --- | --- |
| Subnets and CIDR | VPC and subnets |
| NAT | NAT Gateway |
| Firewall | Security Groups and NACLs |
| Load balancer | ALB / NLB |
| DNS | Route 53 |
| VPN | Site-to-Site VPN |

## Word of the day

**Health check**: an automatic test that checks if a server or website is working.
