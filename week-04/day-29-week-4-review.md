# Day 29 - Week 4 Review

## Scores
| Topic | Quiz |
|---|---|
| Regions, AZs, shared responsibility | 90% |
| IAM | 60% |
| EC2 pricing and security groups | 80% |
| EC2 launch | 60% / 50% |
| EBS, snapshots, AMI | 80% |

## IAM - 10 facts
1. Users = long-term credentials; roles = temporary (STS)
2. Groups contain users only, no nesting
3. Default deny, Allow opens, explicit Deny always wins
4. Identity-based vs resource-based policies (Principal)
5. EC2 and Lambda use roles, never access keys
6. Cross-account: role with trust policy or resource-based policy
7. Role = trust policy (who) + permissions policy (what)
8. Employees SSO: IAM Identity Center; app customers: Cognito
9. Least privilege: specific actions and ARNs; objects need bucket/*
10. Credential report for unused keys; root = MFA and no access keys

## EC2 launch - 10 facts
1. Termination protection blocks console/API terminate
2. Shutdown behavior = Stop for OS-initiated shutdowns
3. Require IMDSv2 to block SSRF credential theft
4. Instance metadata gives the instance its own IP, AZ, ID
5. User data log: /var/log/cloud-init-output.log
6. EC2 Instance Connect: short-lived keys, port 22 needed
7. Session Manager: no ports, no keys, needs SSM Agent and a role
8. DeleteOnTermination = false keeps the root volume
9. Lost key without SSM: move the root volume to a helper and edit authorized_keys
10. Hibernation must be enabled at launch with an encrypted root volume

## Security terms this week
- Least privilege, MFA, shared responsibility, SSRF and IMDSv2, encryption at rest vs in transit

## 🔐 Security angle
If my laptop were stolen: deactivate my access keys in IAM, replace web-key, and rely on MFA and least privilege to limit damage.
