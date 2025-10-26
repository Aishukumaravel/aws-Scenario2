#!/bin/bash
# Example AWS CLI commands to create a security group and allow restricted SSH/Postgres access.
# Replace REGION, VPC_ID, YOUR_IP, and other placeholders before running.

REGION="eu-north-1"
VPC_ID="vpc-xxxxxxxx"
SG_NAME="smv_secure-access-group"

# Create security group (returns the GroupId)
aws ec2 create-security-group --group-name ${SG_NAME} --description "SMV secure access" --vpc-id ${VPC_ID} --region ${REGION}

# Example: allow SSH from your IP only (replace YOUR_IP)
YOUR_IP="13.53.45.205/32"
SG_ID=$(aws ec2 describe-security-groups --filters Name=group-name,Values=${SG_NAME} --region ${REGION} --query 'SecurityGroups[0].GroupId' --output text)

aws ec2 authorize-security-group-ingress --group-id $SG_ID --protocol tcp --port 22 --cidr ${YOUR_IP} --region ${REGION}

# Allow Postgres from a trusted subnet (replace CIDR)
aws ec2 authorize-security-group-ingress --group-id $SG_ID --protocol tcp --port 5432 --cidr 10.0.1.0/24 --region ${REGION}

echo "Created and configured security group $SG_ID"
