# Day 32 - Custom VPC Lab (public + private subnet)

## What I built (us-east-1)
- lab-vpc 10.0.0.0/16 ("VPC only")
- lab-public-1a 10.0.1.0/24 (auto-assign public IPv4 ON)
- lab-private-1a 10.0.2.0/24
- lab-igw attached to lab-vpc
- lab-public-rt: 0.0.0.0/0 -> lab-igw (associated with public subnet)
- lab-private-rt: local only (associated with private subnet)
- lab-web EC2 in public subnet with lab-web-sg, nginx via user data -> curl worked

## Lessons
- Security groups are VPC-scoped; web-sg from the default VPC cannot be used here.
- A subnet is public only because of its route table (0.0.0.0/0 -> IGW) plus a public IP.
- Each /24 subnet has 251 usable IPs.
- Keep the main route table private and use explicit associations.

## Cleanup
- Terminated lab-web. Kept VPC/subnets/IGW/route tables (free) for the Day 34 lab.

## Security angle
Security groups are stateful and allow-only; NACLs are stateless, ordered, and can deny.
A private main route table makes forgotten subnets fail safe.
