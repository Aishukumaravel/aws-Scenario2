# AWS Cloud AI/ML and ETL Pipeline (smv)

This repository contains scripts, Dockerfiles, and instructions to build an end-to-end
AWS-based ETL + ML pipeline using EC2, S3, RDS(Postgres), CloudWatch, and Grafana.

**What's included**
- infrastructure/ : AWS CLI snippets & example Terraform (placeholder) for security groups & EC2
- ec2_setup/ : EC2 bootstrap script (install Docker, Python, Grafana)
- etl/ : Dockerized ETL that downloads CSV from S3 and loads into Postgres
- ml/ : model training & prediction scripts
- monitoring/ : CloudWatch agent config & Grafana setup notes
- docs/ : IAM, AWS CLI setup instructions and screenshots placeholders

**How to use (high level)**
1. Configure AWS CLI and create an IAM user/role as described in docs/aws_cli_setup.md.
2. Launch EC2 instance (eu-north-1) and attach the IAM role `smv-data-ai-role`.
3. Upload CSV files to S3 bucket `smv-data-bucket` (or set S3_BUCKET env var).
4. On EC2, run `ec2_setup/setup_ec2.sh` to install Docker, Docker Compose, Python packages.
5. Build and run the ETL container in `etl/` or use the provided docker build/run commands.
6. Run `ml/train_model.py` after ETL has loaded data into Postgres to train model.
7. Follow `monitoring/` to enable CloudWatch & Grafana dashboards.
8. Use `infrastructure/` CLI snippets to create secure security groups limiting SSH and DB access.
