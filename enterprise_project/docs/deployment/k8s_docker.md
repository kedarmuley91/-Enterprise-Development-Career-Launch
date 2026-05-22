# Containerization & Kubernetes Deployment Guide

This guide details how to build container images for AuraFit and run them inside a Kubernetes environment.

## 🐳 Docker Deployment

The application is containerized using a multi-stage `Dockerfile`.

1. **Build the Container Image**:
   ```bash
   docker build -t aurafit-backend:latest -f docker/Dockerfile .
   ```

2. **Run Local Environment with Docker Compose**:
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```
   This loads:
   - AuraFit FastAPI backend on port `8000`.
   - Prometheus metrics scraper.
   - Grafana telemetry dashboards.

---

## ☸️ Kubernetes Deployment

AuraFit configuration files are stored inside `kubernetes/`.

1. **Create ConfigMaps & Database Credentials**:
   ```bash
   kubectl apply -f kubernetes/configmap.yaml
   kubectl apply -f kubernetes/secret.yaml
   ```

2. **Deploy Pods and Services**:
   ```bash
   kubectl apply -f kubernetes/deployment.yaml
   ```
   Deploy service exposure layers:
   ```bash
   kubectl apply -f kubernetes/service.yaml
   ```

3. **Configure Ingress (Domain Routing)**:
   ```bash
   kubectl apply -f kubernetes/ingress.yaml
   ```
   Routes HTTP and WebSocket channels under a secure host name.
