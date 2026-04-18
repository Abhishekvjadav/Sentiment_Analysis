# 🆘 Docker Troubleshooting Guide

## ❌ Docker is Installed but Won't Start

### Windows

**Problem:** Docker Desktop opens but hangs or shows "Docker daemon not running"

**Solution:**

1. **Force Restart Docker Desktop:**
   - Right-click Docker icon in system tray
   - Click "Quit Docker Desktop"
   - Wait 10 seconds
   - Open Docker Desktop again
   - Wait 30 seconds for it to fully start

2. **Check WSL2 (Windows Subsystem for Linux):**
   ```bash
   wsl --version
   # Should show WSL version 2
   
   # If not installed:
   wsl --install
   # Restart computer
   ```

3. **Check Docker Desktop Settings:**
   - Right-click Docker tray icon → Settings
   - Go to "General" → Check "Use WSL 2 based engine"
   - Go to "Resources" → Ensure CPU/Memory not at minimum
   - Click "Apply & Restart"

4. **If still broken - Full reset:**
   ```bash
   # Uninstall Docker Desktop (from Add/Remove Programs)
   # Download fresh: https://www.docker.com/products/docker-desktop
   # Install fresh
   # Restart computer
   ```

### Mac

**Problem:** Docker starts but hangs

**Solution:**

```bash
# Restart Docker daemon
sudo pkill -f docker
# Wait 5 seconds
# Open Docker app again
```

### Linux

**Problem:** Permission denied errors

**Solution:**

```bash
# Add user to docker group
sudo usermod -aG docker $USER

# Apply new group (restart terminal or)
newgrp docker

# Verify
docker ps
```

---

## ❌ "Cannot find Dockerfile" Error

**Problem:**
```
docker: invalid reference format
```

**Reason:** You're not in the project directory

**Solution:**
```bash
cd c:\Users\hp\Desktop\Sentiment
docker-compose build
```

---

## ❌ "Port 5000 already in use"

**Problem:**
```
ERROR: for sentiment-analyzer Cannot start service sentiment-analyzer: 
driver failed programming external connectivity on endpoint
```

**Reason:** Something else is using port 5000

**Solution 1 - Stop the other service:**
```bash
# See what's using port 5000
netstat -ano | findstr :5000

# Stop the process (Windows)
taskkill /PID <PID> /F

# Try again
docker-compose up
```

**Solution 2 - Use different port:**
Edit `docker-compose.yml`:
```yaml
ports:
  - "5001:5000"  # Change 5000 to 5001
```

Then access at: **http://localhost:5001**

---

## ❌ "Module not found" After Updating Code

**Problem:**
```
ModuleNotFoundError: No module named 'flask'
```

**Reason:** Dependencies changed, need to rebuild

**Solution:**
```bash
docker-compose down
docker-compose up --build
```

---

## ❌ "Cannot connect to Docker daemon"

**Problem:**
```
error during connect: Cannot connect to Docker daemon at
unix:///var/run/docker.sock. Is the docker daemon running?
```

**Reason:** Docker service isn't running

**Solution - Windows/Mac:**
```bash
# Open Docker Desktop app
# Wait 30 seconds
# Try again
```

**Solution - Linux:**
```bash
# Start Docker service
sudo systemctl start docker

# Or start in background
docker run -d hello-world
```

---

## ❌ "Build failed" After Long Download

**Problem:**
```
ERROR: failed to download packages
```

**Reason:** Network interrupted during download

**Solution:**
```bash
# Clear everything and rebuild
docker-compose down -v
docker system prune -a
docker-compose build
```

---

## ❌ Container Keeps Restarting

**Problem:**
```
Restarting with watchdog (windowsapi)
Restarting with watchdog (windowsapi)
[loops forever]
```

**Reason:** Code error in Flask app

**Solution:**
```bash
# Stop container
docker-compose down

# View error logs
docker-compose logs

# Fix the error in app.py

# Restart
docker-compose up --build
```

---

## ❌ "Disk space" Error

**Problem:**
```
write /var/lib/docker/overlay2/...: no space left on device
```

**Reason:** Docker images/containers filling disk

**Solution:**
```bash
# Clean up unused images
docker system prune -a

# Check disk space
df -h

# Remove all old data
docker-compose down -v
docker system prune -a
```

---

## ❌ Database Not Persisting

**Problem:** After stopping container, data is gone

**Reason:** Volume not mounted

**Solution:** Check `docker-compose.yml`:
```yaml
services:
  sentiment-analyzer:
    volumes:
      - ./feedback.db:/app/feedback.db  # ← This must be present
```

---

## ❌ Can't Access http://localhost:5000

**Problem:** Browser says "connection refused"

**Reason:** Container not running or port not exposed

**Solution:**
```bash
# Check if running
docker ps

# Check logs
docker-compose logs

# Verify port mapping
docker port sentiment-analyzer

# Try waiting 5 seconds (startup time)
# Try http://127.0.0.1:5000

# Try refreshing browser (Ctrl+F5)
```

---

## ❌ Model Takes Long to Load

**Problem:** App starts but takes 20+ seconds

**Reason:** First-time startup loads NLTK data

**Solution:** This is normal!
```
First startup:  [Downloading NLTK stopwords...] ~15 seconds
Subsequent:     [Instant] ~2 seconds
```

Let it finish loading, then it's fast.

---

## ✅ Verify Docker Works

Run this test:
```bash
docker run --rm hello-world
```

**Good output:**
```
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

**Bad output:** Error or hanging → Docker not running

---

## 🆘 Last Resort: Nuclear Reset

**When everything is broken:**

```bash
# Stop everything
docker-compose down -v

# Delete all containers
docker container prune -af

# Delete all images
docker image prune -af

# Delete all volumes
docker volume prune -af

# Restart Docker Desktop
# (Windows/Mac: quit and reopen)

# Rebuild fresh
docker-compose up --build
```

---

## 📞 Getting Help

### Step 1: Gather Information
```bash
# Show versions
docker --version
docker-compose --version

# Show logs
docker-compose logs > error.log

# Show running containers
docker ps -a

# Show space usage
docker system df
```

### Step 2: Search Solution
1. Copy your error message
2. Search: `[error message] docker`
3. Check Stack Overflow
4. Check Docker docs

### Step 3: Ask for Help
Provide:
- Error message (full)
- `docker-compose logs` output
- Your OS (Windows/Mac/Linux)
- Docker version
- What you were trying to do

---

## 🎯 Quick Fixes Checklist

- [ ] Docker Desktop is open?
- [ ] Container shows running in `docker ps`?
- [ ] Changed to correct directory?
- [ ] Waited 5+ seconds after `docker-compose up`?
- [ ] Tried different port?
- [ ] Rebuilt with `--build` flag?
- [ ] Checked `docker-compose logs`?
- [ ] Tried `docker-compose down` then `up`?
- [ ] Restarted Docker Desktop?
- [ ] Restarted computer?

---

## 📚 Docker Diagnostic Commands

```bash
# Show everything
docker system df

# Show running containers with stats
docker stats

# Show container logs
docker logs <container-name>

# Show container processes
docker top <container-name>

# Inspect container
docker inspect <container-name>

# Test connectivity
docker run --rm alpine ping google.com

# Check internet in container
docker-compose exec sentiment-analyzer python -c "import urllib.request; print(urllib.request.urlopen('http://google.com').status)"
```

---

**Remember:** Most issues are solved by:
1. Restarting Docker Desktop
2. Running `docker-compose down` then `up`
3. Rebuilding with `--build` flag

Good luck! 🚀
