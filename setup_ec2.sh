#!/bin/bash
# Bootstrap an Ubuntu 22.04 EC2 instance for the smv pipeline.
set -euo pipefail

apt update && apt upgrade -y
apt install -y docker.io python3 python3-pip python3-venv unzip curl git
systemctl enable --now docker

# Add ubuntu user to docker group (may need re-login)
usermod -aG docker ubuntu || true

# Install docker-compose (stable)
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

# Install Python packages globally for management scripts (optional)
pip3 install --upgrade pip
pip3 install boto3 pandas sqlalchemy psycopg2-binary scikit-learn joblib

echo "Bootstrap complete. Log out and back in if you need docker group membership to apply."
