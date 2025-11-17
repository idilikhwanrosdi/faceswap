#!/bin/bash

# FaceSwap Enterprise Web Application Startup Script

set -e

echo "=================================="
echo "FaceSwap Enterprise Setup"
echo "=================================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✓ Docker and Docker Compose are installed"
echo ""

# Check if .env files exist
if [ ! -f "backend/.env" ]; then
    echo "⚠️  Backend .env file not found. Copying from .env.example..."
    cp backend/.env.example backend/.env
    echo "⚠️  Please edit backend/.env and configure your settings!"
    echo ""
fi

if [ ! -f "frontend/.env" ]; then
    echo "⚠️  Frontend .env file not found. Copying from .env.example..."
    cp frontend/.env.example frontend/.env
    echo ""
fi

echo "Starting FaceSwap Enterprise..."
echo ""

# Start services
docker-compose up -d

echo ""
echo "=================================="
echo "✓ FaceSwap Enterprise is starting!"
echo "=================================="
echo ""
echo "Services:"
echo "  Frontend:   http://localhost:3000"
echo "  Backend:    http://localhost:8000"
echo "  API Docs:   http://localhost:8000/api/v1/docs"
echo ""
echo "Default credentials:"
echo "  Email:      admin@example.com"
echo "  Password:   changeme"
echo ""
echo "Checking service status..."
echo ""

# Wait for services to be healthy
sleep 5

docker-compose ps

echo ""
echo "To view logs:"
echo "  docker-compose logs -f"
echo ""
echo "To stop services:"
echo "  docker-compose down"
echo ""
echo "⚠️  IMPORTANT: Change default passwords in production!"
echo "=================================="
