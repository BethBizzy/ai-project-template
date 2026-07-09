# Deployment Guide

## Overview

This guide covers deploying the application to various environments.

## Prerequisites

- Docker and Docker Compose
- Python 3.10+
- Git
- Access to your deployment environment

## Local Development Deployment

### Using Docker Compose

```bash
# Copy environment variables
cp .env.example .env

# Start services
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop services
docker-compose down
```

The API will be available at `http://localhost:8000`

### Manual Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="postgresql://postgres:postgres@localhost:5432/project_db"

# Run migrations (if using Alembic)
alembic upgrade head

# Start the application
python -m uvicorn src.api.app:app --host 0.0.0.0 --port 8000 --reload
```

## Production Deployment

### Environment Setup

1. Create `.env` file with production values:
```bash
cp .env.example .env
# Edit .env with production values
```

2. Key production configuration:
   - `APP_ENV=production`
   - `DEBUG=false`
   - Proper `SECRET_KEY` and `ALGORITHM`
   - Production database credentials
   - LLM provider configuration

### Using Docker

1. Build the image:
```bash
docker build -t project:latest .
```

2. Run the container:
```bash
docker run -d \
  --name project-api \
  -p 8000:8000 \
  --env-file .env \
  -e DATABASE_URL="postgresql://user:password@db:5432/project_db" \
  project:latest
```

### Kubernetes Deployment

Example `kubernetes/deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: project-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: project-api
  template:
    metadata:
      labels:
        app: project-api
    spec:
      containers:
      - name: api
        image: project:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: project-secrets
              key: database-url
        - name: LLM_API_KEY
          valueFrom:
            secretKeyRef:
              name: project-secrets
              key: llm-api-key
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
```

Deploy with:
```bash
kubectl apply -f kubernetes/deployment.yaml
```

## Database Migrations

Using Alembic:

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback to previous version
alembic downgrade -1
```

## Health Checks and Monitoring

### Health Check Endpoint

```bash
curl http://localhost:8000/health
# Expected response: {"status": "healthy"}
```

### Application Logs

Docker Compose:
```bash
docker-compose logs -f api
```

Kubernetes:
```bash
kubectl logs deployment/project-api
```

### Metrics and Monitoring

Configure monitoring through:
- Application logs (see `configs/config.yaml`)
- Prometheus/Grafana integration (optional)
- Cloud provider monitoring (AWS CloudWatch, GCP Monitoring, etc.)

## Troubleshooting

### Database Connection Issues

```bash
# Check database connectivity
docker-compose logs db

# Verify DATABASE_URL is set correctly
echo $DATABASE_URL

# Test database connection
psql $DATABASE_URL
```

### Application Won't Start

```bash
# Check logs
docker-compose logs api

# Verify all environment variables are set
docker-compose config

# Rebuild the image
docker-compose up -d --build
```

### Port Already in Use

```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or use different port
docker run -p 8001:8000 project:latest
```

## Scaling

### Horizontal Scaling

Using Docker Compose:
```bash
docker-compose up -d --scale api=3
```

Using Kubernetes:
```bash
kubectl scale deployment project-api --replicas=5
```

## Backup and Recovery

### Database Backup

```bash
# Using Docker
docker-compose exec db pg_dump -U postgres project_db > backup.sql

# Restore
docker-compose exec -T db psql -U postgres project_db < backup.sql
```

## Security Considerations

1. **Secrets Management**
   - Use environment variables for sensitive data
   - Consider using dedicated secret management (AWS Secrets Manager, HashiCorp Vault)

2. **Database Security**
   - Use strong passwords
   - Restrict database access to application servers only
   - Enable SSL/TLS connections

3. **API Security**
   - Enable authentication/authorization
   - Use HTTPS/TLS in production
   - Implement rate limiting
   - Validate all inputs

4. **Container Security**
   - Scan images for vulnerabilities
   - Run containers as non-root user
   - Use minimal base images

## Rollback Procedures

### Rollback to Previous Version

```bash
# Docker
docker run -d project:previous-tag

# Kubernetes
kubectl rollout undo deployment/project-api

# Or to specific revision
kubectl rollout undo deployment/project-api --to-revision=2
```

## Support

For issues or questions, please:
1. Check the logs
2. Review the architecture documentation
3. Check implementation notes for known issues
4. Contact the development team
