#!/bin/bash

# Quick Docker startup script for Mac/Linux

echo ""
echo "🐳 Starting Sentiment Analyzer with Docker..."
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found! Please install Docker Desktop from https://www.docker.com/products/docker-desktop"
    exit 1
fi

# Check if Docker daemon is running
if ! docker info &> /dev/null; then
    echo "❌ Docker daemon is not running! Please start Docker Desktop."
    exit 1
fi

echo "✅ Docker is available"
echo ""
echo "📦 Building image..."
docker-compose build

if [ $? -ne 0 ]; then
    echo "❌ Build failed!"
    exit 1
fi

echo ""
echo "✅ Build successful!"
echo ""
echo "🚀 Starting container..."
echo ""
docker-compose up

# This will keep running until Ctrl+C is pressed
