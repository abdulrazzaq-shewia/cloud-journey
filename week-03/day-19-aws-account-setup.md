# Day 19 - AWS Account Setup and Security Baseline

## Checklist
- [x] Created AWS account (advanced sign-up, Free plan)
- [x] Root user: MFA enabled (authenticator app)
- [x] Activated IAM user access to billing
- [x] Created admin IAM user with `AdministratorAccess`
- [x] Admin IAM user: MFA enabled
- [x] Default region: `us-east-1` (N. Virginia)
- [x] AWS Budget: $5 monthly cost budget with email alerts
- [x] Free Tier usage alerts enabled

## Root user vs IAM user
| Root user | IAM user |
|---|---|
| Email used at sign-up | Created inside the account |
| Full, unrestricted access | Only what its policies allow |
| Use only for rare account tasks | Use for daily work |

## Key terms
- **IAM** - Identity and Access Management: users, groups, roles, policies
- **Policy** - JSON document that allows or denies actions
- **MFA** - password + one-time code from a device
- **AWS Budgets** - alerts when cost reaches a set amount
- **Region** - a geographic group of data centers (for example `us-east-1`)

## Security rules I follow
1. Never use the root user for daily work
2. MFA on every human user
3. Never commit passwords, access keys, or account IDs to Git
4. Create a budget before creating resources
5. Delete resources after each lab
