# Day 28 - Amazon EFS: Shared Storage Across AZs (Console + CLI)

## What EFS is
- Managed NFS file system for Linux, mounted by many instances across AZs
- Grows automatically; pay per GB stored
- Mount targets: one per AZ, protected by a security group allowing NFS 2049

## Options
| Setting | Choice | Why |
|---|---|---|
| File system type | Regional | Multi-AZ durability (One Zone is cheaper, single AZ) |
| Lifecycle | IA after 30 days, Archive after 90 | Lower cost for cold files |
| Throughput | Elastic | Scales automatically for spiky workloads |
| Encryption at rest | Enabled (KMS) | Must be chosen at creation |
| Mount option | -o tls | Encryption in transit |

## Lab
1. Created efs-sg allowing NFS 2049 from web-sg (security group reference)
2. Created lab-efs (Regional, encrypted, Elastic) with mount targets using efs-sg
3. Launched efs-a (us-east-1a) and efs-b (us-east-1b) with user data installing amazon-efs-utils
4. Mounted EFS with TLS on both; wrote a file on A and read it on B, then the reverse
5. Reviewed lifecycle configuration with the CLI
6. Cleaned up: terminated instances, deleted the file system and efs-sg

## When to use what
| Need | Service |
|---|---|
| One server disk | EBS |
| Temporary fast scratch | Instance store |
| Shared Linux files across AZs | EFS |
| Shared Windows files (SMB, AD) | FSx for Windows File Server |
| HPC parallel file system | FSx for Lustre |

## Security term: encryption at rest vs in transit
- At rest: data encrypted on disk (EFS uses KMS)
- In transit: data encrypted on the network (EFS mount helper with TLS)

## 🔐 Security angle
Allow NFS only from the app security group, keep encryption at rest, mount with TLS, and restrict access with EFS access points or a file system policy.
