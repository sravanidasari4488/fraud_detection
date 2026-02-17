#!/bin/bash

echo "🚀 Deploying Quantum Fraud Detection to IBM Cloud..."
echo "=================================================="

# Check if IBM Cloud CLI is installed
if ! command -v ibmcloud &> /dev/null; then
    echo "❌ IBM Cloud CLI not found. Please install it first:"
    echo "   https://cloud.ibm.com/docs/cli?topic=cli-install-ibmcloud-cli"
    exit 1
fi

# Check if logged in
if ! ibmcloud account show &> /dev/null; then
    echo "🔐 Please login to IBM Cloud..."
    ibmcloud login
fi

# Set target to Cloud Foundry
echo "🎯 Setting target to Cloud Foundry..."
ibmcloud target --cf

# Create database service if it doesn't exist
echo "🗄️  Creating database service..."
if ! ibmcloud service quantum-fraud-db &> /dev/null; then
    ibmcloud service create cloudantNoSQLDB Lite quantum-fraud-db
else
    echo "   Database service already exists"
fi

# Create cache service if it doesn't exist
echo "⚡ Creating cache service..."
if ! ibmcloud service quantum-fraud-cache &> /dev/null; then
    ibmcloud service create rediscloud 30mb quantum-fraud-cache
else
    echo "   Cache service already exists"
fi

# Deploy application
echo "📦 Deploying application..."
ibmcloud app push quantum-fraud-detection

# Bind services
echo "🔗 Binding services..."
ibmcloud service bind quantum-fraud-detection quantum-fraud-db
ibmcloud service bind quantum-fraud-detection quantum-fraud-cache

# Set environment variables
echo "⚙️  Setting environment variables..."
if [ -n "$IBMQ_TOKEN" ]; then
    ibmcloud app env-set quantum-fraud-detection IBMQ_TOKEN=$IBMQ_TOKEN
else
    echo "⚠️  IBMQ_TOKEN not set. Please set it manually:"
    echo "   ibmcloud app env-set quantum-fraud-detection IBMQ_TOKEN=your_token"
fi

ibmcloud app env-set quantum-fraud-detection FLASK_ENV=production
ibmcloud app env-set quantum-fraud-detection SECRET_KEY=$(openssl rand -hex 32)

# Restart application
echo "🔄 Restarting application..."
ibmcloud app restart quantum-fraud-detection

# Wait for application to start
echo "⏳ Waiting for application to start..."
sleep 30

# Check application status
echo "📊 Checking application status..."
ibmcloud app show quantum-fraud-detection

# Get application URL
APP_URL=$(ibmcloud app show quantum-fraud-detection --json | grep -o '"url":"[^"]*"' | cut -d'"' -f4)

echo ""
echo "🎉 Deployment complete!"
echo "🌐 Application URL: https://$APP_URL"
echo "📊 Dashboard: https://$APP_URL/dashboard"
echo "🧪 Test Transaction: https://$APP_URL/test"
echo "📁 CSV Upload: https://$APP_URL/csv"
echo ""
echo "🔗 Useful commands:"
echo "   ibmcloud app logs quantum-fraud-detection"
echo "   ibmcloud app scale quantum-fraud-detection -i 3"
echo "   ibmcloud app delete quantum-fraud-detection"



