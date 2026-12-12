# Day 24 - EC2 Instance Types, Pricing Models, Security Groups

## EC2 building blocks
AMI (template), instance type (CPU/RAM), EBS (disk), security group (firewall), key pair (SSH), user data (first-boot script)

## Instance type name: m7g.large
family m, generation 7, attribute g (Graviton), size large

## Families
| Family | Use |
|---|---|
| t, m | General purpose (t = burstable with CPU credits) |
| c | Compute optimized: batch, HPC, gaming |
| r, x, z | Memory optimized: in-memory databases, caches |
| i, d, h | Storage optimized: high local IOPS |
| p, g, inf, trn | Accelerated: GPU, ML |

## Pricing models
| Model | Use |
|---|---|
| On-Demand | Short-term, unpredictable, no interruption |
| Savings Plans | Steady usage, $/hour commitment 1 or 3 years; Compute SP is the most flexible |
| Reserved Instances | Steady usage of a specific configuration, 1 or 3 years |
| Spot | Up to ~90% off; fault-tolerant work; 2-minute interruption notice |
| Dedicated Host | Physical server; BYOL per-core or per-socket licenses |
| Dedicated Instance | Hardware not shared with other customers |
| Capacity Reservation | Guaranteed capacity in one AZ, no discount, no term |

## Security groups
- Instance-level firewall, allow rules only
- Default: inbound denied, outbound allowed
- Stateful: return traffic is allowed automatically
- Source can be a CIDR or another security group
- Timeout = security group issue; connection refused = application issue

## Exam keywords
| Phrase | Answer |
|---|---|
| Fault-tolerant, can be interrupted | Spot |
| Steady 24/7 for years | Savings Plans or Reserved Instances |
| BYOL per-core licensing | Dedicated Host |
| Guarantee capacity in an AZ | Capacity Reservation |
| Block a specific IP | Network ACL (security groups cannot deny) |

## Hands-on
- Compared instance types with aws ec2 describe-instance-types
- Checked Spot price history per AZ
- Created security group web-sg: SSH from my IP only, HTTP from anywhere
