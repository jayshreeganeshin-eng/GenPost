# GenPost Supreme - Deployment Guide
# "Free to Free, Online to Online, Generate to Post!"

## Quick Start

### Option 1: Docker Compose (Recommended for Self-Hosting)

```bash
cd /workspace/genpost_supreme

# Start all services
docker-compose -f deployments/docker/docker-compose.yml up -d

# View logs
docker-compose -f deployments/docker/docker-compose.yml logs -f

# Stop all services
docker-compose -f deployments/docker/docker-compose.yml down
```

**Access Points:**
- Web GUI: http://localhost:3000
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Grafana: http://localhost:3001
- Prometheus: http://localhost:9090
- MinIO Console: http://localhost:9001

### Option 2: Local Development

```bash
# Install Python dependencies
pip install -r requirements.txt

# Start API server
python -m genpost_supreme.main --server

# In another terminal, start web GUI
cd web_gui
npm install
npm run dev
```

### Option 3: Kubernetes

```bash
kubectl apply -f deployments/kubernetes/
```

---

## Cloud Deployment Options

### AWS Deployment

#### Using ECS (Elastic Container Service)

1. Build and push images to ECR:
```bash
aws ecr create-repository --repository-name genpost-api
docker build -f deployments/docker/Dockerfile.api -t genpost-api .
docker tag genpost-api:latest <account-id>.dkr.ecr.<region>.amazonaws.com/genpost-api:latest
docker push <account-id>.dkr.ecr.<region>.amazonaws.com/genpost-api:latest
```

2. Deploy using ECS Task Definition

#### Using EKS (Kubernetes)

```bash
eksctl create cluster --name genpost-supreme
kubectl apply -f deployments/kubernetes/
```

### Google Cloud Platform

#### Using Cloud Run

```bash
gcloud builds submit --tag gcr.io/<project-id>/genpost-api
gcloud run deploy genpost-api --image gcr.io/<project-id>/genpost-api --platform managed
```

#### Using GKE

```bash
gcloud container clusters create genpost-cluster
kubectl apply -f deployments/kubernetes/
```

### Azure

#### Using AKS

```bash
az aks create --resource-group genpost-rg --name genpost-cluster
kubectl apply -f deployments/kubernetes/
```

### Railway (Free Tier)

1. Connect GitHub repository
2. Add environment variables
3. Deploy automatically

### Render (Free Tier)

1. Create new Web Service
2. Connect repository
3. Configure build command: `pip install -r requirements.txt`
4. Configure start command: `uvicorn backend.api_gateway.main:app --host 0.0.0.0 --port $PORT`

---

## Environment Variables

### Required Variables

```bash
# Database
DATABASE_URL=postgresql://user:password@host:5432/genpost_supreme
MONGODB_URL=mongodb://user:password@host:27017/genpost_supreme
REDIS_URL=redis://host:6379/0

# Object Storage
MINIO_ENDPOINT=minio:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin

# Security
JWT_SECRET=your-super-secret-key-change-in-production
ENCRYPTION_KEY=your-encryption-key-for-zero-knowledge

# AI Services (Optional)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_AI_API_KEY=...
```

---

## Monitoring & Observability

### Prometheus Metrics

Access at: http://localhost:9090

Key metrics tracked:
- API request rates
- Response times
- Error rates
- Database connections
- Queue lengths
- Cache hit rates

### Grafana Dashboards

Access at: http://localhost:3001

Pre-configured dashboards:
1. **System Overview**: CPU, Memory, Request rates
2. **Platform Health**: API status, Rate limits, Success rates
3. **User Analytics**: Active users, Posts per hour, Engagement
4. **AI Performance**: Generation times, Costs, Quality scores
5. **Automation Status**: Running jobs, Success rates, Errors

### ELK Stack (Logging)

Configure Elasticsearch + Logstash + Kibana for centralized logging.

---

## Scaling Considerations

### Horizontal Scaling

- API Gateway: Multiple replicas behind load balancer
- Workers: Scale based on queue length
- Databases: Read replicas for PostgreSQL
- Redis: Cluster mode for high availability

### Vertical Scaling

- Increase container resources (CPU/Memory)
- Use larger database instances
- Optimize database queries

### Caching Strategy

- Redis for session caching
- CDN for static assets
- Database query caching
- API response caching

---

## Security Best Practices

1. **Use HTTPS in Production**
   - Configure SSL/TLS certificates
   - Use Let's Encrypt for free certificates

2. **Secure Environment Variables**
   - Use secrets management (AWS Secrets Manager, HashiCorp Vault)
   - Never commit secrets to version control

3. **Network Security**
   - Use VPC/private networks
   - Configure security groups/firewalls
   - Enable DDoS protection

4. **Database Security**
   - Use strong passwords
   - Enable encryption at rest
   - Regular backups

5. **Zero-Knowledge Architecture**
   - User credentials encrypted client-side
   - Server never sees plaintext passwords

---

## Backup & Recovery

### Database Backups

```bash
# PostgreSQL backup
pg_dump -U genpost genpost_supreme > backup.sql

# MongoDB backup
mongodump --uri="mongodb://..." --out=/backup/mongodb
```

### Automated Backups

Configure cron jobs or use cloud provider backup services.

### Disaster Recovery

1. Maintain off-site backups
2. Document recovery procedures
3. Test recovery regularly
4. Use multi-region deployment for critical systems

---

## Troubleshooting

### Common Issues

#### API not starting
- Check database connectivity
- Verify environment variables
- Review logs: `docker-compose logs api-gateway`

#### High memory usage
- Increase container memory limits
- Optimize database queries
- Check for memory leaks

#### Slow performance
- Enable caching
- Use CDN for static assets
- Optimize database indexes
- Scale horizontally

---

## Support & Community

- **Documentation**: https://docs.genpost-supreme.com
- **GitHub Issues**: Report bugs and request features
- **Discord**: Community support
- **Email**: support@genpost-supreme.com

---

**Philosophy**: "Free to Free, Online to Online, Generate to Post!"

Built with ❤️ for the community. Completely free and open-source forever.
