# Day 33 - NACLs, VPC Peering, VPC Endpoints

## NACL
- Subnet level, stateless, allow + deny, lowest rule number first.
- Default NACL allows all; a new custom NACL denies all until you add rules.

## VPC peering
- Private link between 2 VPCs (cross-account and cross-Region OK).
- Not transitive; no overlapping CIDRs; add routes on BOTH sides.
- Many VPCs + on-prem -> Transit Gateway.

## VPC endpoints
- Gateway endpoint: S3 and DynamoDB only, route-table target, free.
- Interface endpoint (PrivateLink): ENI with private IP, most services, billed hourly + per GB.
- Restrict a bucket to the endpoint with the aws:SourceVpce condition.

## Security angle
VPC Flow Logs record traffic metadata (ACCEPT/REJECT) at VPC, subnet, or ENI level.
Use them to prove which SG or NACL rule is blocking traffic. They do not capture payloads.
