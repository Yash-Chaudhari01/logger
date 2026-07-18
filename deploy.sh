#!/bin/bash

# EC2 Deployment Script for Todo Application
# This script deploys the todo application to an EC2 instance

set -e

echo "Starting deployment..."

# Configuration
APP_DIR="/home/ubuntu/todo-app"
BACKUP_DIR="/home/ubuntu/backups"
DATE=$(date +%Y%m%d_%H%M%S)

# Create backup directory if it doesn't exist
mkdir -p $BACKUP_DIR

# Backup existing application
if [ -d "$APP_DIR" ]; then
    echo "Backing up existing application..."
    tar -czf $BACKUP_DIR/todo_backup_$DATE.tar.gz -C $APP_DIR .
fi

# Create application directory
mkdir -p $APP_DIR

# Copy files to application directory
echo "Copying application files..."
cp -r backend $APP_DIR/
cp -r frontend $APP_DIR/
cp docker-compose.yml $APP_DIR/
cp deploy.sh $APP_DIR/

# Navigate to application directory
cd $APP_DIR

# Create .env file for backend
echo "Creating environment files..."
cat > backend/.env << EOF
PORT=3000
DB_HOST=mysql
DB_USER=todo_user
DB_PASSWORD=todo_password
DB_NAME=todo_db
DB_PORT=3306
FLASK_ENV=production
EOF

# Install Docker if not already installed
if ! command -v docker &> /dev/null; then
    echo "Installing Docker..."
    curl -fsSL https://get.docker.com -o get-docker.sh
    sudo sh get-docker.sh
    sudo usermod -aG docker ubuntu
fi

# Install Docker Compose if not already installed
if ! command -v docker-compose &> /dev/null; then
    echo "Installing Docker Compose..."
    sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
    sudo chmod +x /usr/local/bin/docker-compose
fi

# Stop existing containers
echo "Stopping existing containers..."
cd $APP_DIR
docker-compose down || true

# Build and start containers
echo "Building and starting containers..."
docker-compose up -d --build

# Wait for MySQL to be ready
echo "Waiting for MySQL to be ready..."
sleep 30

# Run database migration
echo "Running database migration..."
docker-compose exec backend python migrations/migrate.py

echo "Deployment completed successfully!"
echo "Application is running at http://$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)"
