# Grafana Setup (notes)
1. Install Grafana on EC2 (Ubuntu):
   sudo apt-get update
   sudo apt-get install -y grafana
   sudo systemctl enable --now grafana-server
2. Open port 3000 in security group (restrict IP)
3. Login: http://<EC2_PUBLIC_IP>:3000 (admin/admin)
4. Add CloudWatch data source and choose region eu-north-1. Use IAM role for auth.
5. Create dashboards for EC2, RDS, S3 metrics (CPUUtilization, DatabaseConnections, BucketSizeBytes etc.)
