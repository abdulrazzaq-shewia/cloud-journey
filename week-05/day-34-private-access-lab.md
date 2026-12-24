# Day 34 - Private Access Lab (bastion, S3 gateway endpoint, NACL test)

## What I did (us-east-1, lab-vpc)
- S3 gateway endpoint on lab-private-rt (route: prefix list -> vpce).
- lab-bastion in public subnet, SG: SSH from My IP only.
- lab-private in private subnet, no public IP, SG: SSH from lab-bastion-sg (SG reference).
- SSH agent forwarding: laptop -> bastion -> private (key never copied to bastion).
- On private instance: curl to internet timed out; aws s3 ls worked (endpoint + IAM role).
- NACL inbound rule 90 DENY SSH from my IP blocked SSH even though the SG allowed it.

## Lessons
- Gateway endpoint = free private path to S3 (same Region only).
- Reference security groups instead of IPs when sources change.
- NACL: lowest rule number wins; NACL is checked at the subnet edge.

## Cleanup
- Terminated both instances, deleted endpoint, deleted lab-vpc; CLI checks empty.

## Security angle
A bastion is an internet-facing host with port 22 open. Session Manager removes open ports
and SSH keys and logs every session; in a no-internet subnet it needs interface endpoints.
