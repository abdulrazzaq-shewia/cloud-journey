# Day 22 - AWS Global Infrastructure and Shared Responsibility

## Regions
- Geographic area with a cluster of data centers (for example us-east-1)
- Regions are isolated; most services are regional
- Choose a region by: 1) compliance / data residency, 2) latency, 3) service availability, 4) pricing

## Availability Zones (AZs)
- One or more discrete data centers in a region, with separate power and networking
- Usually 3 or more per region, connected by low-latency links
- High availability = deploy across multiple AZs
- AZ names (us-east-1a) are mapped differently per account; AZ IDs (use1-az1) are consistent

## Edge and hybrid options
| Option | Use |
|---|---|
| Edge locations | CloudFront caching, Route 53 DNS |
| Local Zones | Low-latency compute in a metro area |
| Wavelength | Low latency inside 5G networks |
| Outposts | AWS hardware in my own data center |

## Global vs regional
- Global: IAM, Route 53, CloudFront, WAF on CloudFront
- Regional: EC2, VPC, RDS, Lambda, EBS
- S3: bucket names are global, buckets live in one region

## Shared responsibility model
- AWS: security OF the cloud (facilities, hardware, network, hypervisor)
- Customer: security IN the cloud (data, IAM, configuration, encryption, EC2 guest OS patching)
- More managed service = less customer responsibility = less operational overhead

## Exam keywords
| Phrase | Answer |
|---|---|
| Highly available / survive AZ failure | Multiple AZs |
| Region outage / disaster recovery | Second region |
| Data must stay in a country | Choose that region, no cross-region copies |
| Global users, static content | CloudFront |
| Single-digit ms in a metro area | Local Zones |
| On-premises with AWS APIs | Outposts |

## Hands-on
Used AWS CloudShell to list regions and Availability Zones (names and IDs) with the AWS CLI.
