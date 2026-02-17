#!/bin/bash

echo "🚀 Deploying Quantum Fraud Detection to IBM Cloud Kubernetes Service..."
echo "====================================================================="

# Check if IBM Cloud CLI is installed
if ! command -v ibmcloud &> /dev/null; then
    echo "❌ IBM Cloud CLI not found. Please install it first:"
    echo "   https://cloud.ibm.com/docs/cli?topic=cli-install-ibmcloud-cli"
    exit 1
fi

# Check if kubectl is installed
if ! command -v kubectl &> /dev/null; then
    echo "❌ kubectl not found. Please install it first:"
    echo "   https://kubernetes.io/docs/tasks/tools/install-kubectl/"
    exit 1
fi

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install it first:"
    echo "   https://docs.docker.com/get-docker/"
    exit 1
fi

# Login to IBM Cloud
echo "🔐 Logging into IBM Cloud..."
ibmcloud login

# Set target to Kubernetes
echo "🎯 Setting target to Kubernetes..."
ibmcloud target --cf

# Get cluster name
echo "🔍 Getting cluster information..."
CLUSTER_NAME=$(ibmcloud ks clusters --json | jq -r '.[0].name')
if [ "$CLUSTER_NAME" = "null" ] || [ -z "$CLUSTER_NAME" ]; then
    echo "❌ No Kubernetes cluster found. Please create one first:"
    echo "   ibmcloud ks cluster create classic --name quantum-fraud-cluster --zone us-south-1"
    exit 1
fi

echo "📦 Using cluster: $CLUSTER_NAME"

# Get cluster config
echo "⚙️  Getting cluster configuration..."
ibmcloud ks cluster config --cluster $CLUSTER_NAME

# Get container registry namespace
echo "🏗️  Setting up container registry..."
NAMESPACE=$(ibmcloud cr namespaces --json | jq -r '.[0].name')
if [ "$NAMESPACE" = "null" ] || [ -z "$NAMESPACE" ]; then
    echo "❌ No container registry namespace found. Please create one first:"
    echo "   ibmcloud cr namespace-add your-namespace"
    exit 1
fi

echo "📦 Using namespace: $NAMESPACE"

# Build Docker image
echo "🐳 Building Docker image..."
docker build -t quantum-fraud-detection .

# Tag image for IBM Container Registry
echo "🏷️  Tagging image..."
docker tag quantum-fraud-detection us.icr.io/$NAMESPACE/quantum-fraud-detection:latest

# Push image to registry
echo "📤 Pushing image to registry..."
ibmcloud cr login
docker push us.icr.io/$NAMESPACE/quantum-fraud-detection:latest

# Create secret for IBM Quantum token
echo "🔐 Creating Kubernetes secret..."
if [ -n "$IBMQ_TOKEN" ]; then
    kubectl create secret generic ibmq-secret --from-literal=token=$IBMQ_TOKEN --dry-run=client -o yaml | kubectl apply -f -
else
    echo "⚠️  IBMQ_TOKEN not set. Please create secret manually:"
    echo "   kubectl create secret generic ibmq-secret --from-literal=token=your_token"
fi

# Update deployment with correct namespace
echo "📝 Updating deployment configuration..."
sed "s/your-namespace/$NAMESPACE/g" k8s/deployment.yaml > k8s/deployment-updated.yaml

# Deploy to Kubernetes
echo "🚀 Deploying to Kubernetes..."
kubectl apply -f k8s/deployment-updated.yaml

# Wait for deployment to be ready
echo "⏳ Waiting for deployment to be ready..."
kubectl rollout status deployment/quantum-fraud-detection

# Get service information
echo "📊 Getting service information..."
kubectl get service quantum-fraud-service

# Get ingress information
echo "🌐 Getting ingress information..."
kubectl get ingress quantum-fraud-ingress

echo ""
echo "🎉 Deployment complete!"
echo "📊 Check deployment status:"
echo "   kubectl get pods -l app=quantum-fraud-detection"
echo "   kubectl logs -l app=quantum-fraud-detection"
echo ""
echo "🔗 Useful commands:"
echo "   kubectl scale deployment quantum-fraud-detection --replicas=5"
echo "   kubectl delete deployment quantum-fraud-detection"
echo "   kubectl port-forward service/quantum-fraud-service 8080:80"
