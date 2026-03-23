#!/bin/bash

echo "========================================="
echo "MyTube Setup Script"
echo "========================================="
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

echo "✅ Docker is installed"
echo "✅ Docker Compose is installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    
    # Generate a random secret key
    SECRET_KEY=$(openssl rand -hex 32 2>/dev/null || cat /dev/urandom | tr -dc 'a-zA-Z0-9' | fold -w 64 | head -n 1)
    
    # Update the .env file with the generated secret key
    if [ -f .env ]; then
        sed -i "s/your-secret-key-here-change-this/$SECRET_KEY/" .env
        echo "✅ Created .env file with generated secret key"
    fi
else
    echo "⚠️  .env file already exists, skipping creation"
fi

echo ""
echo "========================================="
echo "Configuration"
echo "========================================="
echo ""
echo "Please edit the .env file to configure:"
echo "  - APP_NAME (default: MyTube)"
echo "  - BASE_URL (default: http://localhost:8080)"
echo "  - EXTERNAL_PORT (default: 8080)"
echo "  - ADMIN_USERNAME (default: admin)"
echo "  - ADMIN_PASSWORD (default: changeme)"
echo ""
echo "You can edit it now or later with: nano .env"
echo ""

read -p "Do you want to edit .env now? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    ${EDITOR:-nano} .env
fi

echo ""
echo "========================================="
echo "Building and Starting Application"
echo "========================================="
echo ""

# Build and start the container
echo "🔨 Building Docker image..."
docker-compose build

echo ""
echo "🚀 Starting MyTube..."
docker-compose up -d

# Get the configured port and URL from .env
PORT=$(grep EXTERNAL_PORT .env 2>/dev/null | cut -d '=' -f2 || echo "8080")
BASE_URL=$(grep BASE_URL .env 2>/dev/null | cut -d '=' -f2 || echo "http://localhost:8080")
APP_NAME=$(grep APP_NAME .env 2>/dev/null | cut -d '=' -f2 || echo "MyTube")

echo ""
echo "========================================="
echo "Setup Complete! 🎉"
echo "========================================="
echo ""
echo "Your $APP_NAME instance is now running!"
echo ""
echo "Access your application at:"
echo "  👨‍👩‍👧‍👦 Student Interface: $BASE_URL"
echo "  🔐 Admin Panel: $BASE_URL/admin/login"
echo ""
echo "Default admin credentials (if not changed):"
echo "  Username: admin"
echo "  Password: changeme"
echo ""
echo "⚠️  IMPORTANT: Change the default password in production!"
echo ""
echo "Useful commands:"
echo "  View logs: docker-compose logs -f"
echo "  Stop app: docker-compose down"
echo "  Restart app: docker-compose restart"
echo ""
echo "📖 For more information, see README.md"
echo ""
