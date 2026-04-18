# 🐳 Docker Setup for Student Feedback Sentiment Analyzer

## Quick Start with Docker

### Option 1: Docker Compose (Easiest)
```bash
docker-compose up --build
```

Then open: **http://localhost:5000**

Press `Ctrl+C` to stop.

---

### Option 2: Docker CLI

**Build the image:**
```bash
docker build -t sentiment-analyzer .
```

**Run the container:**
```bash
docker run -p 5000:5000 -v %cd%\feedback.db:/app/feedback.db sentiment-analyzer
```

Then open: **http://localhost:5000**

---

## What Docker Does

| Component | Benefit |
|-----------|---------|
| **Isolated Environment** | Works the same on any machine (Windows, Mac, Linux) |
| **No Installation Needed** | No need to install Python locally |
| **Reproducible** | Exact same versions every time |
| **Easy Deployment** | Push to cloud with one command |
| **Clean System** | No cluttering your computer |

---

## Docker Commands Reference

```bash
# Build image
docker build -t sentiment-analyzer .

# Run container
docker run -p 5000:5000 sentiment-analyzer

# Run in background
docker run -d -p 5000:5000 --name sentiment sentiment-analyzer

# Stop container
docker stop sentiment

# Start stopped container
docker start sentiment

# View running containers
docker ps

# View logs
docker logs sentiment

# Enter container shell
docker exec -it sentiment /bin/bash

# Remove container
docker rm sentiment

# Remove image
docker rmi sentiment-analyzer
```

---

## Using Docker Compose

**Start:**
```bash
docker-compose up
```

**Start in background:**
```bash
docker-compose up -d
```

**Stop:**
```bash
docker-compose down
```

**View logs:**
```bash
docker-compose logs -f
```

**Rebuild after code changes:**
```bash
docker-compose up --build
```

---

## Deploying to Cloud

### AWS ECS
```bash
aws ecr create-repository --repository-name sentiment-analyzer
docker tag sentiment-analyzer:latest <account-id>.dkr.ecr.<region>.amazonaws.com/sentiment-analyzer:latest
docker push <account-id>.dkr.ecr.<region>.amazonaws.com/sentiment-analyzer:latest
```

### Google Cloud Run
```bash
gcloud builds submit --tag gcr.io/<project-id>/sentiment-analyzer
gcloud run deploy sentiment-analyzer --image gcr.io/<project-id>/sentiment-analyzer --platform managed --region us-central1 --port 5000
```

### Azure Container Instances
```bash
az acr build --registry <registry-name> --image sentiment-analyzer:latest .
az container create --resource-group <group> --name sentiment-analyzer --image <registry>.azurecr.io/sentiment-analyzer:latest --ports 5000 --ip-address public
```

### Docker Hub
```bash
docker tag sentiment-analyzer:latest <username>/sentiment-analyzer:latest
docker push <username>/sentiment-analyzer:latest
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "Port 5000 already in use" | `docker-compose down` or change port in docker-compose.yml |
| "Cannot find Dockerfile" | Make sure you're in the project directory |
| "Module not found" | Rebuild: `docker-compose up --build` |
| "Database not persisting" | Check `volumes:` in docker-compose.yml |
| "Container keeps restarting" | View logs: `docker-compose logs` |

---

## File Structure

```
sentiment-analyzer/
├── Dockerfile              # Container build instructions
├── docker-compose.yml      # Orchestration config
├── .dockerignore          # Files to exclude
├── app.py
├── train_model.py
├── feedback_data.csv
├── sentiment_model.pkl
├── requirements.txt
└── templates/
    └── index.html
```

---

## Production Setup

For production, modify `docker-compose.yml`:

```yaml
sentiment-analyzer:
  build: .
  restart: always
  environment:
    - FLASK_ENV=production
  ports:
    - "5000:5000"
  healthcheck:
    test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
    interval: 30s
    timeout: 3s
    retries: 3
  logging:
    driver: "json-file"
    options:
      max-size: "10m"
      max-file: "3"
```

---

**Status:** ✅ Ready for Docker deployment!
