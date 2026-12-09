# Day 23 - IAM Deep Dive and AWS CLI

## IAM building blocks
| Block | Description |
|---|---|
| User | Person or app with long-term credentials |
| Group | Collection of users; permissions apply to all members; no nesting |
| Role | Identity assumed for temporary credentials (STS); used by AWS services, other accounts, federated users |
| Policy | JSON document that allows or denies actions on resources |

## Policy structure
- Version: "2012-10-17"
- Effect: Allow or Deny
- Action: service:operation (for example s3:PutObject)
- Resource: ARN (bucket ARN vs bucket/* for objects)
- Condition: optional rules (IP, MFA, tags)

## Policy evaluation
1. Default: implicit deny
2. An Allow grants access
3. An explicit Deny always wins

## Policy types
- Identity-based (user, group, role) vs resource-based (bucket policy, includes Principal)
- AWS managed, customer managed, inline

## Roles
- Trust policy: who can assume the role
- Permissions policy: what the role can do
- EC2 uses roles through an instance profile; Lambda through an execution role

## Exam keywords
| Phrase | Answer |
|---|---|
| EC2 or Lambda needs access to another service | IAM role |
| Most secure, do not store credentials | Role, not access keys |
| Another account needs access | Cross-account role or resource-based policy |
| Many users with the same permissions | IAM group |
| Employees with SSO across accounts | IAM Identity Center |
| App customers sign up and sign in | Amazon Cognito |
| Find unused access keys | IAM credential report |

## Hands-on
- Created groups admins (AdministratorAccess) and readonly (ReadOnlyAccess)
- Moved my admin user's permissions from a direct policy to the admins group
- Created role ec2-s3-readonly-role (trusted entity: EC2, AmazonS3ReadOnlyAccess)
- Installed AWS CLI v2 and configured it with aws configure
- Used aws sts get-caller-identity, aws iam list-users, list-groups, list-roles
- Created and deleted a customer managed least-privilege policy with the CLI

## Security notes
- Access keys live in ~/.aws/credentials, never in the repository
- Never use access keys on EC2; use roles
