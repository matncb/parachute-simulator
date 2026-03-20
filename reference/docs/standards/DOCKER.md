# Docker Guide - Pescaria App

**Version**: 2.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ Active - MANDATORY for all development

---

## ⚠️ CRITICAL RULE: Docker Mandatory for Development

**ALL development MUST use Docker Compose for local environment.**

### Why Docker is Mandatory

1. **Consistency**: Same environment for all developers (no "works on my machine")
2. **Onboarding**: LLM agents get full context in <5 minutes (MCP queries)
3. **Dependencies**: PostgreSQL, Redis, LocalStack (AWS emulator) preconfigured
4. **Isolation**: No conflicts with other projects on your machine
5. **Production Parity**: Dev environment mirrors production infrastructure

### What You Need

- **Docker Desktop**: Required for Mac/Windows, Docker Engine for Linux
- **Docker Compose**: Included with Docker Desktop, separate install on Linux
- **Minimum**: 4GB RAM allocated to Docker, 20GB disk space

---

## 1. Quick Start (10 Minutes)

### Step 1: Install Docker

**macOS**:
```bash
# Install Docker Desktop from https://www.docker.com/products/docker-desktop
# Or via Homebrew
brew install --cask docker
```

**Windows**:
```bash
# Install Docker Desktop from https://www.docker.com/products/docker-desktop
# Requires WSL2 (Windows Subsystem for Linux 2)
```

**Linux (Ubuntu/Debian)**:
```bash
# Install Docker Engine
sudo apt-get update
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-compose-plugin

# Add user to docker group (avoid sudo)
sudo usermod -aG docker $USER
newgrp docker
```

### Step 2: Verify Installation

```bash
docker --version
# Expected: Docker version 24.0.0 or higher

docker compose version
# Expected: Docker Compose version v2.20.0 or higher
```

### Step 3: Start Entire Stack

```bash
# Clone repository
git clone git@github.com:matncb/pescaria-app.git
cd pescaria-app

# Start all services (database, Redis, backend, frontend)
docker compose up -d

# Verify all containers running
docker compose ps

# Expected output:
# NAME                  STATUS   PORTS
# pescaria-postgres     Up       0.0.0.0:5432->5432/tcp
# pescaria-redis        Up       0.0.0.0:6379->6379/tcp
# pescaria-localstack   Up       0.0.0.0:4566->4566/tcp
# pescaria-backend      Up       0.0.0.0:3000->3000/tcp
# pescaria-mobile       Up       0.0.0.0:8080->80/tcp (web build)
```

### Step 4: Access Services

| Service | URL | Credentials |
|---------|-----|-------------|
| **Backend API** | http://localhost:3000 | N/A |
| **Swagger Docs** | http://localhost:3000/docs | N/A |
| **Frontend Web** | http://localhost:8080 | N/A |
| **PostgreSQL** | localhost:5432 | User: `pescaria`, Password: `pescaria_dev`, DB: `pescaria_dev` |
| **Redis** | localhost:6379 | No password (dev only) |
| **LocalStack (AWS)** | http://localhost:4566 | Access Key: `test`, Secret: `test` |
| **PgAdmin** | http://localhost:5050 | Email: `admin@pescaria.app`, Password: `admin` |

---

## 2. Docker Compose Structure

### 2.1 Main docker-compose.yml

**Location**: `/docker-compose.yml` (project root)

```yaml
version: '3.8'

services:
  # PostgreSQL Database with PostGIS
  postgres:
    image: postgis/postgis:15-3.3
    container_name: pescaria-postgres
    restart: unless-stopped
    environment:
      POSTGRES_USER: pescaria
      POSTGRES_PASSWORD: pescaria_dev
      POSTGRES_DB: pescaria_dev
      PGDATA: /var/lib/postgresql/data/pgdata
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./infra/docker/postgres/init.sql:/docker-entrypoint-initdb.d/init.sql
    networks:
      - pescaria-network
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U pescaria -d pescaria_dev"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis Cache
  redis:
    image: redis:7-alpine
    container_name: pescaria-redis
    restart: unless-stopped
    command: redis-server --appendonly yes
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    networks:
      - pescaria-network
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 5

  # LocalStack (AWS Services Emulator for local development)
  localstack:
    image: localstack/localstack:latest
    container_name: pescaria-localstack
    restart: unless-stopped
    environment:
      SERVICES: s3,sqs,sns,ses
      DEFAULT_REGION: us-east-1
      DATA_DIR: /tmp/localstack/data
      DEBUG: 1
    ports:
      - "4566:4566"  # Main endpoint
      - "4571:4571"  # S3 endpoint (optional)
    volumes:
      - localstack_data:/tmp/localstack
      - ./infra/docker/localstack/init-aws.sh:/etc/localstack/init/ready.d/init-aws.sh
    networks:
      - pescaria-network

  # PgAdmin (Database UI - Optional)
  pgadmin:
    image: dpage/pgadmin4:latest
    container_name: pescaria-pgadmin
    restart: unless-stopped
    environment:
      PGADMIN_DEFAULT_EMAIL: admin@pescaria.app
      PGADMIN_DEFAULT_PASSWORD: admin
      PGADMIN_CONFIG_SERVER_MODE: 'False'
    ports:
      - "5050:80"
    volumes:
      - pgadmin_data:/var/lib/pgadmin
      - ./infra/docker/pgadmin/servers.json:/pgadmin4/servers.json
    networks:
      - pescaria-network
    depends_on:
      - postgres

  # Backend (NestJS API)
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
      target: development
    container_name: pescaria-backend
    restart: unless-stopped
    environment:
      NODE_ENV: development
      DATABASE_URL: postgresql://pescaria:pescaria_dev@postgres:5432/pescaria_dev
      REDIS_HOST: redis
      REDIS_PORT: 6379
      JWT_SECRET: dev-secret-change-in-production
      AWS_ENDPOINT: http://localstack:4566
      AWS_ACCESS_KEY_ID: test
      AWS_SECRET_ACCESS_KEY: test
      AWS_REGION: us-east-1
    ports:
      - "3000:3000"   # API
      - "9229:9229"   # Debugger
    volumes:
      - ./backend:/app
      - /app/node_modules  # Prevent node_modules from being overwritten
    networks:
      - pescaria-network
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy
    command: npm run start:dev  # Hot reload with Nest

  # Mobile (Flutter Web Build - Optional for local testing)
  mobile-web:
    build:
      context: ./mobile
      dockerfile: Dockerfile
      target: development
    container_name: pescaria-mobile-web
    restart: unless-stopped
    ports:
      - "8080:80"
    volumes:
      - ./mobile:/app
    networks:
      - pescaria-network

networks:
  pescaria-network:
    driver: bridge

volumes:
  postgres_data:
  redis_data:
  localstack_data:
  pgadmin_data:
```

### 2.2 Backend Dockerfile

**Location**: `/backend/Dockerfile`

```dockerfile
# Multi-stage build for optimized images

# Base stage - common dependencies
FROM node:20-alpine AS base
WORKDIR /app
RUN apk add --no-cache libc6-compat

# Dependencies stage - install all dependencies
FROM base AS dependencies
COPY package*.json ./
RUN npm ci

# Development stage - hot reload enabled
FROM base AS development
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
EXPOSE 3000 9229
CMD ["npm", "run", "start:dev"]

# Build stage - compile TypeScript
FROM base AS builder
WORKDIR /app
COPY --from=dependencies /app/node_modules ./node_modules
COPY . .
RUN npm run build

# Production stage - minimal image
FROM base AS production
WORKDIR /app
ENV NODE_ENV=production

# Copy only production dependencies
COPY package*.json ./
RUN npm ci --only=production && npm cache clean --force

# Copy compiled code
COPY --from=builder /app/dist ./dist

# Create non-root user for security
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nestjs -u 1001
USER nestjs

EXPOSE 3000
CMD ["node", "dist/main.js"]
```

### 2.3 Mobile Dockerfile

**Location**: `/mobile/Dockerfile`

```dockerfile
# Flutter web build for local testing

# Build stage
FROM ghcr.io/cirruslabs/flutter:3.16.0 AS builder
WORKDIR /app

# Copy dependencies
COPY pubspec.yaml pubspec.lock ./
RUN flutter pub get

# Copy source code
COPY . .

# Build web app
RUN flutter build web --release

# Production stage - nginx to serve static files
FROM nginx:alpine AS production
COPY --from=builder /app/build/web /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

---

## 3. Common Docker Commands

### 3.1 Starting & Stopping

```bash
# Start all services (detached mode - runs in background)
docker compose up -d

# Start specific service
docker compose up -d postgres redis

# Stop all services (keeps data)
docker compose stop

# Stop and remove all containers (keeps data in volumes)
docker compose down

# Stop and remove everything including volumes (⚠️ DELETES ALL DATA)
docker compose down -v

# Restart specific service
docker compose restart backend
```

### 3.2 Viewing Logs

```bash
# View logs from all services
docker compose logs

# Follow logs in real-time
docker compose logs -f

# Logs from specific service
docker compose logs backend

# Last 100 lines
docker compose logs --tail=100 backend

# Logs from last 10 minutes
docker compose logs --since 10m backend
```

### 3.3 Executing Commands

```bash
# Run command in running container
docker compose exec backend npm run migration:run
docker compose exec postgres psql -U pescaria -d pescaria_dev

# Run command in new container (if service not running)
docker compose run --rm backend npm test

# Open shell in container
docker compose exec backend sh
docker compose exec postgres bash

# PostgreSQL shell
docker compose exec postgres psql -U pescaria -d pescaria_dev
```

### 3.4 Database Operations

```bash
# Run migrations
docker compose exec backend npm run migration:run

# Rollback last migration
docker compose exec backend npm run migration:revert

# Generate new migration
docker compose exec backend npm run migration:generate -- -n MigrationName

# Seed database with sample data
docker compose exec backend npm run seed:run

# Backup database
docker compose exec postgres pg_dump -U pescaria pescaria_dev > backup.sql

# Restore database
cat backup.sql | docker compose exec -T postgres psql -U pescaria -d pescaria_dev

# Reset database (⚠️ DELETES ALL DATA)
docker compose down -v
docker compose up -d postgres
docker compose exec backend npm run migration:run
docker compose exec backend npm run seed:run
```

### 3.5 Rebuilding Images

```bash
# Rebuild all images (after Dockerfile changes)
docker compose build

# Rebuild specific service
docker compose build backend

# Rebuild without cache (clean build)
docker compose build --no-cache backend

# Rebuild and restart
docker compose up -d --build backend
```

### 3.6 Inspecting Containers

```bash
# List running containers
docker compose ps

# List all containers (including stopped)
docker compose ps -a

# View resource usage (CPU, memory)
docker stats

# Inspect container details
docker inspect pescaria-backend

# View container IP address
docker inspect pescaria-backend | grep IPAddress
```

---

## 4. Development Workflows

### 4.1 First-Time Setup

```bash
# 1. Clone repository
git clone git@github.com:matncb/pescaria-app.git
cd pescaria-app

# 2. Copy environment files
cp backend/.env.example backend/.env
cp mobile/.env.example mobile/.env

# 3. Start infrastructure (database, Redis, LocalStack)
docker compose up -d postgres redis localstack

# 4. Wait for database to be ready (check logs)
docker compose logs -f postgres
# Wait for "database system is ready to accept connections"

# 5. Run database migrations
docker compose exec backend npm run migration:run

# 6. Seed database with sample data (optional)
docker compose exec backend npm run seed:run

# 7. Start backend (with hot reload)
docker compose up -d backend

# 8. Verify backend is running
curl http://localhost:3000/health
# Expected: {"status":"ok"}

# 9. Access Swagger docs
open http://localhost:3000/docs
```

### 4.2 Daily Development

```bash
# Morning: Start all services
docker compose up -d

# Check status
docker compose ps

# View backend logs (follow mode)
docker compose logs -f backend

# Make code changes...
# (Backend auto-reloads via nodemon, no restart needed)

# Run tests
docker compose exec backend npm test

# Run specific test file
docker compose exec backend npm test -- catches.service.spec.ts

# Evening: Stop services (keeps data)
docker compose stop

# Or leave running overnight (uses minimal resources when idle)
```

### 4.3 Adding New Service

**Example**: Adding Elasticsearch for search

1. **Add to docker-compose.yml**:

```yaml
  elasticsearch:
    image: docker.elastic.co/elasticsearch/elasticsearch:8.10.0
    container_name: pescaria-elasticsearch
    restart: unless-stopped
    environment:
      discovery.type: single-node
      ES_JAVA_OPTS: "-Xms512m -Xmx512m"
      xpack.security.enabled: false
    ports:
      - "9200:9200"
    volumes:
      - elasticsearch_data:/usr/share/elasticsearch/data
    networks:
      - pescaria-network

volumes:
  # ... existing volumes
  elasticsearch_data:
```

2. **Start new service**:

```bash
docker compose up -d elasticsearch
```

3. **Update backend environment**:

```bash
# backend/.env
ELASTICSEARCH_URL=http://elasticsearch:9200
```

4. **Restart backend to pick up new env var**:

```bash
docker compose restart backend
```

---

## 5. Troubleshooting

### 5.1 Common Issues

#### Issue: Port Already in Use

```bash
# Error: "port is already allocated" or "address already in use"

# Find process using port 5432 (example)
lsof -i :5432

# Kill process
kill -9 <PID>

# Or change port in docker-compose.yml
# Change "5432:5432" to "5433:5432" (host:container)
```

#### Issue: Container Won't Start

```bash
# Check logs for errors
docker compose logs backend

# Common causes:
# 1. Dependency not ready (database still starting)
#    Solution: Add healthcheck to depends_on

# 2. Port conflict
#    Solution: Change host port in docker-compose.yml

# 3. Missing environment variables
#    Solution: Check .env file exists and is complete

# 4. Syntax error in Dockerfile
#    Solution: Rebuild with docker compose build --no-cache
```

#### Issue: Database Connection Refused

```bash
# Error: "ECONNREFUSED" or "Connection refused"

# 1. Check database is running
docker compose ps postgres
# Should show "Up" status

# 2. Check database logs
docker compose logs postgres
# Look for "database system is ready to accept connections"

# 3. Verify connection string in backend/.env
# Use service name (postgres) not localhost
DATABASE_URL=postgresql://pescaria:pescaria_dev@postgres:5432/pescaria_dev
#                                              ^^^^^^^^ service name, not "localhost"

# 4. Test connection from backend container
docker compose exec backend ping postgres
docker compose exec backend nc -zv postgres 5432
```

#### Issue: Out of Disk Space

```bash
# Check Docker disk usage
docker system df

# Clean up unused images, containers, volumes
docker system prune -a --volumes

# ⚠️ WARNING: This deletes ALL stopped containers, unused images, and volumes
# Make sure to backup important data first
```

#### Issue: Slow Performance

```bash
# 1. Increase Docker Desktop memory allocation
# Docker Desktop → Settings → Resources → Memory: 6GB+

# 2. Disable unused services
docker compose stop mobile-web pgadmin

# 3. Check resource usage
docker stats

# 4. Prune old images/containers
docker system prune
```

---

## 6. Production Deployment (AWS ECS)

### 6.1 Production Dockerfile Differences

**Development**:
- Hot reload enabled (nodemon, volume mounts)
- Source code mounted (no rebuild needed)
- Debug ports exposed (9229)
- Larger image size (includes dev dependencies)

**Production**:
- Compiled code only (dist/ folder)
- No source code in image
- Production dependencies only
- Multi-stage build (smaller image)
- Non-root user for security
- Optimized layers for caching

### 6.2 Building Production Image

```bash
# Build for production target
docker build -t pescaria-backend:latest --target production ./backend

# Tag for ECR (AWS Container Registry)
docker tag pescaria-backend:latest 123456789012.dkr.ecr.us-east-1.amazonaws.com/pescaria-backend:latest

# Push to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 123456789012.dkr.ecr.us-east-1.amazonaws.com
docker push 123456789012.dkr.ecr.us-east-1.amazonaws.com/pescaria-backend:latest
```

### 6.3 ECS Task Definition

**Location**: `/infra/terraform/modules/ecs/task-definition.json`

```json
{
  "family": "pescaria-backend",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "containerDefinitions": [
    {
      "name": "backend",
      "image": "123456789012.dkr.ecr.us-east-1.amazonaws.com/pescaria-backend:latest",
      "portMappings": [
        {
          "containerPort": 3000,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {"name": "NODE_ENV", "value": "production"},
        {"name": "DATABASE_URL", "value": "postgresql://pescaria:PASSWORD@pescaria-db.cluster-abc.us-east-1.rds.amazonaws.com:5432/pescaria_prod"}
      ],
      "secrets": [
        {"name": "JWT_SECRET", "valueFrom": "arn:aws:secretsmanager:us-east-1:123456789012:secret:pescaria/jwt-secret"},
        {"name": "AWS_ACCESS_KEY_ID", "valueFrom": "arn:aws:secretsmanager:us-east-1:123456789012:secret:pescaria/aws-access-key"},
        {"name": "AWS_SECRET_ACCESS_KEY", "valueFrom": "arn:aws:secretsmanager:us-east-1:123456789012:secret:pescaria/aws-secret-key"}
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/pescaria-backend",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      },
      "healthCheck": {
        "command": ["CMD-SHELL", "curl -f http://localhost:3000/health || exit 1"],
        "interval": 30,
        "timeout": 5,
        "retries": 3,
        "startPeriod": 60
      }
    }
  ]
}
```

---

## 7. Docker Best Practices

### 7.1 Dockerfile Best Practices

**✅ DO**:
- Use official base images (`node:20-alpine`, `postgres:15`)
- Multi-stage builds (separate build and production stages)
- Minimize layers (combine RUN commands with `&&`)
- Use `.dockerignore` to exclude unnecessary files
- Run as non-root user in production
- Pin specific versions (not `latest`)
- Order layers by change frequency (dependencies before source code)

**❌ DON'T**:
- Use `latest` tag in production
- Run as root user in production
- Copy `node_modules` into container (use `COPY package*.json` then `RUN npm ci`)
- Include secrets in Dockerfile (use environment variables)
- Expose unnecessary ports
- Run multiple processes in one container (use Docker Compose instead)

### 7.2 docker-compose.yml Best Practices

**✅ DO**:
- Use named volumes for persistent data
- Use networks to isolate services
- Add healthchecks for dependencies
- Use `restart: unless-stopped` for production-like behavior
- Pin image versions (`postgres:15`, not `postgres:latest`)
- Use environment variables for configuration
- Add resource limits in production

**❌ DON'T**:
- Use `privileged: true` (security risk)
- Mount entire home directory (`~:/app`)
- Expose all ports (`0.0.0.0:*`)
- Use default passwords in production
- Forget to add volumes for databases (data loss on restart)

### 7.3 Security Best Practices

```dockerfile
# ✅ GOOD: Run as non-root user
FROM node:20-alpine
RUN addgroup -g 1001 -S nodejs && adduser -S nestjs -u 1001
USER nestjs
CMD ["node", "dist/main.js"]

# ❌ BAD: Running as root (default)
FROM node:20-alpine
CMD ["node", "dist/main.js"]
```

```yaml
# ✅ GOOD: Use secrets from environment or secrets manager
services:
  backend:
    environment:
      DATABASE_URL: ${DATABASE_URL}
      JWT_SECRET: ${JWT_SECRET}

# ❌ BAD: Hardcoded secrets in docker-compose.yml
services:
  backend:
    environment:
      DATABASE_URL: postgresql://user:password123@postgres:5432/db
      JWT_SECRET: my-secret-key
```

---

## 8. CI/CD Integration

### 8.1 GitHub Actions Workflow

**Location**: `.github/workflows/docker-build.yml`

```yaml
name: Docker Build and Push

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

env:
  AWS_REGION: us-east-1
  ECR_REPOSITORY: pescaria-backend

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout code
        uses: actions/checkout@v3

      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: ${{ env.AWS_REGION }}

      - name: Login to Amazon ECR
        id: login-ecr
        uses: aws-actions/amazon-ecr-login@v1

      - name: Build, tag, and push image to Amazon ECR
        env:
          ECR_REGISTRY: ${{ steps.login-ecr.outputs.registry }}
          IMAGE_TAG: ${{ github.sha }}
        run: |
          docker build -t $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG --target production ./backend
          docker tag $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG $ECR_REGISTRY/$ECR_REPOSITORY:latest
          docker push $ECR_REGISTRY/$ECR_REPOSITORY:$IMAGE_TAG
          docker push $ECR_REGISTRY/$ECR_REPOSITORY:latest

      - name: Update ECS service
        run: |
          aws ecs update-service --cluster pescaria-prod --service pescaria-backend --force-new-deployment
```

---

## 9. Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-02-01 | 2.0 | Initial DOCKER.md for Planning v2.0 |

---

**MANDATORY FOR ALL DEVELOPMENT**  
**Last Updated**: February 13, 2026  
**Questions?** Ask DevOps Lead or check [MAIN.md](MAIN.md)
