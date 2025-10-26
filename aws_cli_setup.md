# AWS CLI & IAM Setup (notes)

1. Install AWS CLI (Linux):
   curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
   unzip awscliv2.zip
   sudo ./aws/install
   aws --version

2. Configure AWS CLI (use an IAM user, not root):
   aws configure
   # Provide Access Key ID, Secret Access Key, default region (eu-north-1), default output (json)

3. Verify identity:
   aws sts get-caller-identity

4. Create an IAM user via console or CLI with programmatic access and attach policies:
   - AmazonEC2FullAccess (for demo; use least privilege in production)
   - AmazonS3FullAccess
   - AmazonRDSFullAccess

5. Create an EC2 IAM role `smv-data-ai-role` with policies:
   - AmazonS3ReadOnlyAccess
   - CloudWatchAgentServerPolicy

Keep Access Keys and .pem files secure (do not commit them to git).
