@echo off
REM Quick Docker startup script for Windows

echo.
echo 🐳 Starting Sentiment Analyzer with Docker...
echo.

REM Check if Docker is installed
where docker >nul 2>nul
if errorlevel 1 (
    echo ❌ Docker not found! Please install Docker Desktop from https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

REM Check if Docker daemon is running
docker info >nul 2>nul
if errorlevel 1 (
    echo ❌ Docker daemon is not running! Please start Docker Desktop.
    pause
    exit /b 1
)

echo ✅ Docker is available
echo.
echo 📦 Building image...
docker-compose build

if errorlevel 1 (
    echo ❌ Build failed!
    pause
    exit /b 1
)

echo.
echo ✅ Build successful!
echo.
echo 🚀 Starting container...
echo.
docker-compose up

REM This will keep running until Ctrl+C is pressed
