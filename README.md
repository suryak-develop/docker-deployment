# Dockerized Application Deployment

A Python Flask web application containerized with Docker and deployed on AWS EC2. Ensures consistent, portable deployments across local and cloud environments.

## Tech Stack
- **Python / Flask** — Web application
- **Docker** — Containerization
- **Docker Compose** — Multi-container management
- **Gunicorn** — Production WSGI server
- **AWS EC2** — Cloud deployment (Ubuntu)

## Project Structure

```
docker-deployment/
├── app.py               # Flask application
├── Dockerfile           # Docker image instructions
├── docker-compose.yml   # Container orchestration
├── requirements.txt     # Python dependencies
├── deploy.sh            # EC2 setup & deploy script
└── .dockerignore        # Files excluded from image
```

## Run Locally

```bash
# Clone the repo
git clone https://github.com/suryak-develop/docker-deployment.git
cd docker-deployment

# Build and run with Docker Compose
docker-compose up --build

# App runs at http://localhost:5000
```

## Run with Docker Only (no Compose)

```bash
# Build image
docker build -t surya-flask-app .

# Run container
docker run -d -p 5000:5000 --name flask_app surya-flask-app

# Check logs
docker logs flask_app

# Stop container
docker stop flask_app
```

## Deploy on AWS EC2

### Step 1 — Launch EC2
1. AWS Console → EC2 → Launch Instance
2. **Ubuntu 22.04 LTS**, **t2.micro** (free tier)
3. Security group: open port **22 (SSH)** and **5000 (Custom TCP)**

### Step 2 — Connect and Deploy
```bash
# SSH into EC2
ssh -i your-key.pem ubuntu@<EC2-PUBLIC-IP>

# Run deploy script
bash deploy.sh
```

### Step 3 — Verify
```bash
docker ps                        # Check container is running
curl http://localhost:5000/api/status   # Test API
```

## API Endpoints

| Endpoint      | Method | Description          |
|---------------|--------|----------------------|
| `/`           | GET    | Web UI homepage      |
| `/api/status` | GET    | Container status JSON|

## Key Docker Commands

```bash
docker-compose up -d --build   # Build and start in background
docker-compose down            # Stop and remove containers
docker images                  # List built images
docker ps                      # List running containers
docker logs flask_app          # View application logs
```

## Author
**Surya K** — [LinkedIn](https://linkedin.com/in/suryak-develop) | [GitHub](https://github.com/suryak-develop)
