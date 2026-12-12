# Day 25 - First EC2 Web Server (Nginx + User Data)

## What I built
- Amazon Linux 2023 t3.micro instance in us-east-1
- Security group web-sg: SSH from my IP only, HTTP from anywhere
- IAM role ec2-s3-readonly-role attached through an instance profile (no access keys on the server)
- IMDSv2 required (HttpTokens=required)
- User data script (scripts/user-data-nginx.sh) installs Nginx and writes a page with the instance ID and AZ from instance metadata

## Steps (AWS CLI)
1. Created an ed25519 key pair and saved it with chmod 400
2. Looked up the latest AL2023 AMI from SSM Parameter Store
3. Launched with run-instances (key, security group, instance profile, IMDSv2, user data, Name tag)
4. Tested with curl and a browser, then connected with SSH
5. Verified the role with aws sts get-caller-identity (assumed-role ARN)
6. Stopped and started the instance: the public IP changed
7. Terminated the instance and verified nothing was left running

## Key concepts
| Concept | Note |
|---|---|
| User data | Script that runs once as root at first boot |
| Instance metadata | 169.254.169.254; IMDSv2 requires a session token |
| Public IPv4 | Changes on stop/start |
| Elastic IP | Fixed public IP; charged even when unused |
| Stop | Keeps EBS, loses RAM, no compute charge |
| Hibernate | Saves RAM to encrypted root EBS for fast resume |
| Terminate | Deletes the instance and, by default, the root volume |
| Session Manager | Shell access without port 22 or SSH keys |

## Troubleshooting
- Timeout = security group or network
- Connection refused = service not running yet
- User data log: /var/log/cloud-init-output.log
