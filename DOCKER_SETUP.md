# 🐳 Complete Docker Setup Guide

## Prerequisites

### Windows 10/11
1. **Download Docker Desktop:** https://www.docker.com/products/docker-desktop
2. **Install** and restart your computer
3. **Verify:** Open PowerShell and run:
   ```bash
   docker --version
   docker run hello-world
   ```

### Mac/Linux
```bash
# Mac (Homebrew)
brew install docker docker-compose

# Linux
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
```

---

## 🚀 Quick Start (Copy-Paste Ready)

### Step 1: Make sure Docker Desktop is running
- Windows/Mac: Look for Docker icon in system tray
- Should show "Docker is running"

### Step 2: Navigate to project
```bash
cd c:\Users\hp\Desktop\Sentiment
```

### Step 3: Build the image
```bash
docker-compose build
```

**Output:**
```
[+] Building 45.2s (12/12) FINISHED
 => => naming to sentiment-sentiment-analyzer:latest
```

### Step 4: Run the container
```bash
docker-compose up
```

**Output:**
```
sentiment-analyzer  | ✓ Model loaded successfully
sentiment-analyzer  | ✓ Database initialized
sentiment-analyzer  | ✓ Starting Flask server at http://localhost:5000
```

### Step 5: Open in browser
**http://localhost:5000**

---

## 🛑 Stop the Container

Press **Ctrl+C** in terminal, or in another terminal:
```bash
docker-compose down
```

---

## 📊 Available Docker Commands

### Run in background
```bash
docker-compose up -d
```

### View logs
```bash
docker-compose logs -f
```

### Stop container
```bash
docker-compose down
```

### Remove everything (including data)
```bash
docker-compose down -v
```

### Rebuild after code changes
```bash
docker-compose up --build
```

### Access container shell
```bash
docker-compose exec sentiment-analyzer bash
```

---

## 🔧 Troubleshooting

### "Docker daemon is not running"
**Solution:** 
- Windows/Mac: Open Docker Desktop from Start Menu / Applications
- Wait 30 seconds for it to fully start
- Try again: `docker --version`

### "Port 5000 already in use"
**Solution 1:** Stop previous container
```bash
docker-compose down
```

**Solution 2:** Change port in docker-compose.yml
```yaml
ports:
  - "5001:5000"  # Change to 5001
```

### "Cannot find Dockerfile"
**Solution:** Make sure you're in the correct directory
```bash
cd c:\Users\hp\Desktop\Sentiment
ls  # Should show Dockerfile, docker-compose.yml, app.py
```

### "Module not found after changes"
**Solution:** Rebuild the image
```bash
docker-compose up --build
```

### "Database not saving"
**Solution:** Check docker-compose.yml has volumes configured:
```yaml
volumes:
  - ./feedback.db:/app/feedback.db
```

---

## 📁 Project Structure with Docker

```
c:\Users\hp\Desktop\Sentiment\
├── Dockerfile                 # ← Container blueprint
├── docker-compose.yml         # ← Simple runner config
├── .dockerignore             # ← Files to exclude
├── app.py
├── train_model.py
├── sentiment_model.pkl
├── feedback_data.csv
├── requirements.txt
├── templates/
│   └── index.html
└── feedback.db               # ← Persisted data (volume mount)
```

---

## 🌍 Deploy to Cloud

### Option 1: Docker Hub (Free)
```bash
# Create account at hub.docker.com

# Login
docker login

# Tag image
docker tag sentiment-sentiment-analyzer:latest <username>/sentiment-analyzer:latest

# Push
docker push <username>/sentiment-analyzer:latest

# Anyone can now run:
docker run -p 5000:5000 <username>/sentiment-analyzer:latest
```

### Option 2: AWS
```bash
# Deploy to AWS ECS with one command
docker-compose -f docker-compose.yml config | aws ecs cli compose --project-name sentiment --cluster-name myCluster up
```

### Option 3: Heroku
```bash
heroku create sentiment-analyzer
heroku container:push web
heroku container:release web
heroku open
```

### Option 4: DigitalOcean
- Create account at digitalocean.com
- Create App Platform
- Connect GitHub repo
- Auto-deploy on push

---

## 🎯 Development Workflow with Docker

### Scenario 1: Quick Testing
```bash
docker-compose up              # Run once
# Test in browser
# Press Ctrl+C to stop
```

### Scenario 2: Continuous Development
```bash
docker-compose up -d           # Run in background
# Make code changes
docker-compose logs            # View output
docker-compose restart         # Restart if needed
docker-compose down            # Stop when done
```

### Scenario 3: Running Multiple Versions
```bash
# Terminal 1 - v1
docker run -p 5001:5000 sentiment-v1:latest

# Terminal 2 - v2
docker run -p 5002:5000 sentiment-v2:latest

# Access at:
# http://localhost:5001  (v1)
# http://localhost:5002  (v2)
```

---

## 📊 Docker vs Traditional Setup

| Aspect | Docker | Traditional |
|--------|--------|-----------|
| **Setup Time** | 2 minutes | 10+ minutes |
| **Dependency Issues** | None | Possible |
| **Works on Any OS** | Yes | Sometimes |
| **Size** | ~500MB image | Python install varies |
| **Deployment** | One command | Complex |
| **Isolation** | Perfect | Risky |
| **Scaling** | Easy | Hard |

---

## ✅ Verification Checklist

After `docker-compose up`:

- [ ] Server line shows "Running on http://127.0.0.1:5000"
- [ ] Browser shows sentiment analyzer at http://localhost:5000
- [ ] Can type feedback and get predictions
- [ ] Dashboard shows statistics
- [ ] No "ERROR" lines in logs

---

## 🎓 Learning Docker (Advanced)

```bash
# Images - templates for containers
docker images                          # List images
docker build -t myimage:latest .      # Build an image
docker rmi myimage                    # Delete image

# Containers - running instances
docker ps                             # List running containers
docker ps -a                          # List all containers
docker run -d -p 8000:5000 myimage   # Run container
docker stop <container-id>           # Stop container
docker rm <container-id>             # Delete container

# Logs and debugging
docker logs <container-id>           # View logs
docker logs -f <container-id>        # Follow logs
docker exec -it <container-id> bash  # Enter container shell

# Files and volumes
docker cp <container>:/app/db ./     # Copy from container
docker volume ls                     # List volumes
docker volume inspect <volume>       # Details about volume
```

---

## 🚨 Emergency Recovery

**Everything broken? Reset Docker:**
```bash
docker-compose down -v              # Stop and delete
docker system prune -a              # Clean everything
docker-compose up --build           # Rebuild fresh
```

---

## 📞 Need Help?

1. Check logs: `docker-compose logs`
2. Verify image: `docker images | grep sentiment`
3. Restart Docker Desktop (the app)
4. Google the error message
5. Check Docker docs: https://docs.docker.com

---

**Status:** ✅ All Docker files ready!  
**Next:** Run `docker-compose up` when Docker Desktop is running.
