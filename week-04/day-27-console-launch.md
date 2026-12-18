# Day 27 - Launching EC2 in the Console (every field explained)

## Launch page sections
| Section | Concept | Exam angle |
|---|---|---|
| Name and tags | Tags | Find resources, track cost |
| Application and OS Images | AMI (regional) | Golden AMI = fast launch; copy to use in another Region |
| Instance type | Family and size | C = CPU, R = RAM, T = burstable |
| Key pair | SSH login | Lost private key cannot be downloaded again |
| Network settings | VPC, subnet (= AZ), public IP, security group | Timeout = SG; refused = app down |
| Configure storage | Root EBS volume | Delete on termination, encryption |
| IAM instance profile | Role with temporary credentials | Never store access keys on EC2 |
| Metadata version | IMDSv2 | Blocks SSRF credential theft |
| User data | First-boot script | Runs once; never put secrets in it |
| Termination protection | Blocks console/API terminate | Prevents accidental deletion |
| Hibernate | Saves RAM to EBS | Fast resume after long warm-up |

## Lab
- Launched web-console with web-sg, web-key, ec2-s3-readonly-role, IMDSv2, Nginx user data, and termination protection
- Tested the page in the browser; tried EC2 Instance Connect (needs port 22 from the AWS IP range)
- Saw termination protection block a terminate
- Verified all settings with describe-instances, describe-instance-attribute, base64 -d, curl, and sts over SSH
- Disabled termination protection, terminated the instance, and checked for leftovers

## Mistakes I avoid now
- Select existing security group (web-sg) instead of creating launch-wizard groups
- Always choose a key pair and a Name tag
- Fill in user data before creating an AMI
