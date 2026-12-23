# Day 31 - VPC Basics

## Key points
- VPC = private network in one Region, defined by a CIDR (e.g. 10.0.0.0/16).
- Subnet = slice of the VPC in one AZ; AWS reserves 5 IPs per subnet (/24 = 251 usable).
- Route table: every table has the "local" route for traffic inside the VPC.
- Public subnet = route 0.0.0.0/0 -> Internet Gateway.
- Private subnet = no IGW route; outbound internet via NAT Gateway.
- NAT Gateway lives in a public subnet, needs an Elastic IP, and is AZ-scoped (one per AZ for HA).
- NAT Gateway and Elastic IP are billed hourly - delete the same day.

## Default VPC check (CLI)
- describe-vpcs, describe-subnets, describe-route-tables, describe-internet-gateways

## Security angle
Network segmentation: databases go in private subnets with no route to the internet,
so a security group mistake alone cannot expose them (defense in depth).
