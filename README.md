# ☁️ Cloud Journey

Documenting my path from Computer Science graduate to **Cloud Engineer**, while working full-time.

## 🎯 Goal

Become job-ready for **Junior Cloud Engineer / DevOps** roles by building real projects on AWS and earning the **AWS Certified Solutions Architect – Associate** certification.

- **Start date:** November 16, 2026
- **Duration:** 20 weeks (~14 hours/week), finishing April 4, 2027
- **Target certification:** AWS Certified Solutions Architect – Associate (SAA-C03), planned for week 10 (January 2027)
- **Next step after the plan:** AWS SysOps / DevOps Engineer, CKA, or CompTIA Security+

## 🗺️ Roadmap

| Phase | Weeks | Focus | Outcome | Status |
| --- | --- | --- | --- | --- |
| 1. Foundations | 1–3 | Linux, Networking, Bash & Python, Git | Automation scripts on GitHub, secure AWS account | ✅ Done |
| 2. AWS Solutions Architect | 4–10 | IAM, EC2, VPC, S3, RDS, ELB, Auto Scaling, Lambda | SAA certification + Projects 1 & 2 | ⏳ In progress |
| 3. DevOps Tooling | 11–15 | Docker, Terraform, GitHub Actions (CI/CD) | Projects 3 & 4 (Cloud Resume Challenge) | ⬜ Not started |
| 4. Kubernetes & Job Search | 16–20 | Kubernetes, Helm, EKS, final project | Project 5 + resume + interviews | ⬜ Not started |

## 🛠️ Projects

| # | Project | Tech | Status |
| --- | --- | --- | --- |
| 1 | Static website with HTTPS | S3, CloudFront, Route 53 | ⬜ |
| 2 | Scalable web app | VPC, EC2, ALB, Auto Scaling, RDS | ⬜ |
| 3 | Infrastructure as Code | Terraform (rebuild of Project 2) | ⬜ |
| 4 | Cloud Resume Challenge | S3, CloudFront, Lambda, API Gateway, DynamoDB, Terraform, GitHub Actions | ⬜ |
| 5 | Containerized app with CI/CD | Docker, ECS/EKS, Terraform, GitHub Actions, CloudWatch | ⬜ |

## 📂 Repository structure

```
cloud-journey/
├── README.md
├── week-01/          Linux: commands, permissions, processes, SSH, Bandit 0-10
│   └── scripts/      hello.sh, system-report.sh
├── week-02/          Networking + Bash: subnetting, DNS, HTTP, cron
│   └── scripts/      disk-monitor.sh, health-report.sh, ping-check.sh
├── week-03/          Python, Git branches and PRs, APIs, AWS account setup
│   ├── data/         servers.json, report.json, weather.json
│   └── scripts/      basics.py, inventory.py, weather_api.py
└── ...               one folder per week (20 weeks)
```

Each `week-XX` folder holds daily notes (`day-NN-*.md`), scripts, and lab work for that week.

## 🧰 Environment

- Windows + WSL 2 (Ubuntu)
- VS Code with the WSL extension
- Git + GitHub (SSH authentication)

## 📫 Connect

- GitHub: [@abdulrazzaq-shewia](https://github.com/abdulrazzaq-shewia)
