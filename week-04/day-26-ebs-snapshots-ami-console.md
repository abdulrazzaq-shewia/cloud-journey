# Day 26 - EBS, Snapshots, and Golden AMI (Console + CLI)

## Console steps
1. Created an encrypted 1 GiB gp3 volume (data-1) in the same AZ as the instance and attached it as /dev/sdf
2. Formatted it with XFS over SSH, mounted it at /data, and wrote a file
3. Created a snapshot (data-1-snap) and restored it as a new volume in a different AZ (data-1-copy)
4. Created a golden AMI (web-golden-day26) from the instance and launched web-2 from it with no user data
5. Cleaned up: terminated instances, deregistered the AMI, deleted snapshots and available volumes

## CLI checks
- describe-volumes with a Name tag filter to confirm AZ, type, encryption, and attachment
- describe-images --owners self to confirm the AMI
- Final checks: no instances, volumes, snapshots, or AMIs left

## Lessons
- EBS volumes are locked to one AZ; the attach dialog only shows instances in the same AZ
- Snapshot then create volume is the way to move data between AZs (copy snapshot for Regions)
- An AMI captures all attached volumes, so instances launched from it get copies of extra volumes
- Extra volumes survive termination by default and must be deleted manually
- Data baked into an AMI can go stale (web-2 showed the original instance ID)
