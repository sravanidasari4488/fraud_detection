# 🚀 IBM Cloud Deployment Guide

## 🎯 **Deployment Options**

### **Option 1: IBM Cloud Foundry (Recommended)**
- **Best for:** Quick deployment, easy scaling
- **Cost:** Pay-as-you-go
- **Features:** Auto-scaling, load balancing, SSL

### **Option 2: IBM Cloud Kubernetes Service (IKS)**
- **Best for:** Production, microservices
- **Cost:** More expensive but powerful
- **Features:** Container orchestration, high availability

### **Option 3: IBM Cloud Functions (Serverless)**
- **Best for:** Event-driven, cost-effective
- **Cost:** Pay per execution
- **Features:** Auto-scaling, no server management

### **Option 4: IBM Cloud Virtual Servers**
- **Best for:** Full control, custom setup
- **Cost:** Fixed monthly cost
- **Features:** Complete server access

---

## 🏗️ **Option 1: IBM Cloud Foundry Deployment**

### **Prerequisites:**
1. IBM Cloud Account
2. IBM Cloud CLI installed
3. Python 3.8+ locally

### **Step 1: Install IBM Cloud CLI**
```bash
# Windows
curl -fsSL https://clis.cloud.ibm.com/install/windows | sh

# macOS
curl -fsSL https://clis.cloud.ibm.com/install/macos | sh

# Linux
curl -fsSL https://clis.cloud.ibm.com/install/linux | sh
```

### **Step 2: Login to IBM Cloud**
```bash
ibmcloud login
ibmcloud target --cf
```

### **Step 3: Create Application Files**

Create `manifest.yml`:
```yaml
applications:
- name: quantum-fraud-detection
  memory: 512M
  instances: 1
  buildpack: python_buildpack
  env:
    IBMQ_TOKEN: ${IBMQ_TOKEN}
    FLASK_ENV: production
    PORT: 8080
  services:
    - quantum-fraud-db
```

Create `Procfile`:
```
web: python quantum_fraud_detection_advanced.py
```

Create `runtime.txt`:
```
python-3.9.18
```

### **Step 4: Deploy**
```bash
# Create database service (optional)
ibmcloud service create cloudantNoSQLDB Lite quantum-fraud-db

# Deploy application
ibmcloud app push quantum-fraud-detection

# Check status
ibmcloud app list
```

---

## 🐳 **Option 2: IBM Cloud Kubernetes Service (IKS)**

### **Step 1: Create Kubernetes Cluster**
```bash
# Create cluster
ibmcloud ks cluster create classic --name quantum-fraud-cluster --zone us-south-1

# Wait for cluster to be ready
ibmcloud ks cluster get --cluster quantum-fraud-cluster
```

### **Step 2: Create Dockerfile**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements_advanced.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements_advanced.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8080

# Set environment variables
ENV FLASK_ENV=production
ENV PORT=8080

# Run application
CMD ["python", "quantum_fraud_detection_advanced.py"]
```

### **Step 3: Create Kubernetes Deployment**
```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: quantum-fraud-detection
spec:
  replicas: 3
  selector:
    matchLabels:
      app: quantum-fraud-detection
  template:
    metadata:
      labels:
        app: quantum-fraud-detection
    spec:
      containers:
      - name: quantum-fraud-detection
        image: quantum-fraud-detection:latest
        ports:
        - containerPort: 8080
        env:
        - name: IBMQ_TOKEN
          valueFrom:
            secretKeyRef:
              name: ibmq-secret
              key: token
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "1Gi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: quantum-fraud-service
spec:
  selector:
    app: quantum-fraud-detection
  ports:
  - port: 80
    targetPort: 8080
  type: LoadBalancer
```

### **Step 4: Deploy to Kubernetes**
```bash
# Build and push Docker image
docker build -t quantum-fraud-detection .
docker tag quantum-fraud-detection us.icr.io/your-namespace/quantum-fraud-detection
docker push us.icr.io/your-namespace/quantum-fraud-detection

# Create secret for IBM Quantum token
kubectl create secret generic ibmq-secret --from-literal=token=your_ibmq_token

# Deploy to cluster
kubectl apply -f deployment.yaml
```

---

## ⚡ **Option 3: IBM Cloud Functions (Serverless)**

### **Step 1: Create Function Package**
```bash
# Create function package
ibmcloud fn package create quantum-fraud-detection

# Create action
ibmcloud fn action create quantum-fraud-detection/detect-fraud detect_fraud.py --kind python:3.9
```

### **Step 2: Create Function Code**
```python
# detect_fraud.py
import json
import os
from quantum_fraud_detection_advanced import AdvancedQuantumFraudDetector

def main(args):
    # Initialize detector
    detector = AdvancedQuantumFraudDetector()
    
    # Get transaction data
    transaction = args.get('transaction', {})
    
    # Detect fraud
    result = detector.detect_fraud_real_time(transaction)
    
    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps(result)
    }
```

### **Step 3: Deploy Function**
```bash
# Deploy function
ibmcloud fn action update quantum-fraud-detection/detect-fraud detect_fraud.py

# Create API gateway
ibmcloud fn api create /fraud /detect POST quantum-fraud-detection/detect-fraud
```

---

## 🖥️ **Option 4: IBM Cloud Virtual Servers**

### **Step 1: Create Virtual Server**
```bash
# Create virtual server
ibmcloud sl vs create \
  --hostname quantum-fraud-server \
  --domain yourdomain.com \
  --cpu 2 \
  --memory 4096 \
  --os UBUNTU_LATEST \
  --datacenter us-south-1
```

### **Step 2: Setup Server**
```bash
# SSH to server
ssh root@your-server-ip

# Update system
apt update && apt upgrade -y

# Install Python and dependencies
apt install -y python3 python3-pip nginx

# Clone repository
git clone https://github.com/your-repo/quantum-fraud-detection.git
cd quantum-fraud-detection

# Install Python dependencies
pip3 install -r requirements_advanced.txt

# Setup environment variables
echo "IBMQ_TOKEN=your_token_here" > .env
```

### **Step 3: Setup Nginx**
```nginx
# /etc/nginx/sites-available/quantum-fraud
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### **Step 4: Setup Systemd Service**
```ini
# /etc/systemd/system/quantum-fraud.service
[Unit]
Description=Quantum Fraud Detection System
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/quantum-fraud-detection
Environment=PATH=/usr/bin:/usr/local/bin
ExecStart=/usr/bin/python3 quantum_fraud_detection_advanced.py
Restart=always

[Install]
WantedBy=multi-user.target
```

---

## 🔧 **Environment Configuration**

### **Create Environment File**
```bash
# .env.production
IBMQ_TOKEN=your_ibmq_token_here
FLASK_ENV=production
PORT=8080
DATABASE_URL=your_database_url
REDIS_URL=your_redis_url
```

### **IBM Cloud Services Integration**
```bash
# Create Cloudant database
ibmcloud service create cloudantNoSQLDB Lite quantum-db

# Create Redis cache
ibmcloud service create rediscloud 30mb quantum-cache

# Bind services to app
ibmcloud service bind quantum-fraud-detection quantum-db
ibmcloud service bind quantum-fraud-detection quantum-cache
```

---

## 📊 **Monitoring and Logging**

### **IBM Cloud Monitoring**
```bash
# Enable monitoring
ibmcloud monitoring service-instance-create quantum-monitoring

# View logs
ibmcloud app logs quantum-fraud-detection

# Monitor metrics
ibmcloud app events quantum-fraud-detection
```

### **Application Monitoring**
```python
# Add to quantum_fraud_detection_advanced.py
import logging
from ibm_cloud_monitoring import CloudMonitoring

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Monitor performance
monitor = CloudMonitoring()
monitor.record_metric('fraud_detection_time', processing_time)
monitor.record_metric('fraud_detection_accuracy', accuracy)
```

---

## 🔒 **Security Configuration**

### **SSL/TLS Setup**
```bash
# IBM Cloud Foundry (automatic)
# SSL is automatically provided

# Custom domain with SSL
ibmcloud app domain-create your-domain.com
ibmcloud app domain-map your-domain.com quantum-fraud-detection
```

### **Environment Variables**
```bash
# Set production environment variables
ibmcloud app env-set quantum-fraud-detection IBMQ_TOKEN=your_token
ibmcloud app env-set quantum-fraud-detection FLASK_ENV=production
ibmcloud app env-set quantum-fraud-detection SECRET_KEY=your_secret_key
```

---

## 🚀 **Deployment Commands**

### **Quick Deploy Script**
```bash
#!/bin/bash
# deploy.sh

echo "🚀 Deploying Quantum Fraud Detection to IBM Cloud..."

# Login to IBM Cloud
ibmcloud login

# Set target
ibmcloud target --cf

# Create services
ibmcloud service create cloudantNoSQLDB Lite quantum-db
ibmcloud service create rediscloud 30mb quantum-cache

# Deploy application
ibmcloud app push quantum-fraud-detection

# Bind services
ibmcloud service bind quantum-fraud-detection quantum-db
ibmcloud service bind quantum-fraud-detection quantum-cache

# Set environment variables
ibmcloud app env-set quantum-fraud-detection IBMQ_TOKEN=$IBMQ_TOKEN
ibmcloud app env-set quantum-fraud-detection FLASK_ENV=production

# Restart application
ibmcloud app restart quantum-fraud-detection

echo "✅ Deployment complete!"
echo "🌐 Application URL: https://quantum-fraud-detection.us-south.cf.appdomain.cloud"
```

---

## 📈 **Scaling Configuration**

### **Auto-scaling (Cloud Foundry)**
```yaml
# manifest.yml
applications:
- name: quantum-fraud-detection
  memory: 512M
  instances: 1
  buildpack: python_buildpack
  env:
    IBMQ_TOKEN: ${IBMQ_TOKEN}
    FLASK_ENV: production
    PORT: 8080
  services:
    - quantum-fraud-db
  scaling:
    min_instances: 1
    max_instances: 10
    cpu_threshold: 70
```

### **Load Balancing (Kubernetes)**
```yaml
# ingress.yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: quantum-fraud-ingress
  annotations:
    kubernetes.io/ingress.class: nginx
spec:
  rules:
  - host: quantum-fraud.yourdomain.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: quantum-fraud-service
            port:
              number: 80
```

---

## 🎯 **Recommended Deployment Strategy**

### **For Development/Testing:**
- **Use:** IBM Cloud Foundry
- **Reason:** Quick deployment, easy updates
- **Cost:** Low

### **For Production:**
- **Use:** IBM Cloud Kubernetes Service
- **Reason:** High availability, auto-scaling
- **Cost:** Medium to High

### **For Hackathon Demo:**
- **Use:** IBM Cloud Foundry
- **Reason:** Fast deployment, impressive URL
- **Cost:** Low

---

## 🔗 **Useful IBM Cloud Commands**

```bash
# List applications
ibmcloud app list

# View application details
ibmcloud app show quantum-fraud-detection

# View logs
ibmcloud app logs quantum-fraud-detection

# Scale application
ibmcloud app scale quantum-fraud-detection -i 3

# Update application
ibmcloud app push quantum-fraud-detection

# Delete application
ibmcloud app delete quantum-fraud-detection
```

---

## 🎉 **Success Indicators**

When successfully deployed, you'll see:

```
✅ Application deployed successfully!
🌐 URL: https://quantum-fraud-detection.us-south.cf.appdomain.cloud
📊 Status: Running
🔧 Instances: 1/1
💾 Memory: 512M
```

**Your quantum fraud detection system is now running on IBM Cloud!** 🚀
