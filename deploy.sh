#!/bin/bash
# ============================================================
# Docker EC2 Setup & Deploy Script
# Run this on your EC2 instance (Ubuntu 22.04)
# Usage: bash deploy.sh
# ============================================================

echo ">>> Installing Docker..."
sudo apt update
sudo apt install -y docker.io docker-compose
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker ubuntu

echo ">>> Cloning repository..."
cd ~
git clone https://github.com/suryak-develop/docker-deployment.git
cd docker-deployment

echo ">>> Building and starting Docker container..."
docker-compose up -d --build

echo ">>> Container status:"
docker ps

echo ""
echo ">>> App is running at http://<EC2-PUBLIC-IP>:5000"
