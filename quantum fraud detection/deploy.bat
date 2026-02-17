@echo off
echo 🚀 Deploying Quantum Fraud Detection to IBM Cloud...
echo ==================================================

REM Check if IBM Cloud CLI is installed
ibmcloud --version >nul 2>&1
if errorlevel 1 (
    echo ❌ IBM Cloud CLI not found. Please install it first:
    echo    https://cloud.ibm.com/docs/cli?topic=cli-install-ibmcloud-cli
    pause
    exit /b 1
)

REM Check if logged in
ibmcloud account show >nul 2>&1
if errorlevel 1 (
    echo 🔐 Please login to IBM Cloud...
    ibmcloud login
)

REM Set target to Cloud Foundry
echo 🎯 Setting target to Cloud Foundry...
ibmcloud target --cf

REM Create database service if it doesn't exist
echo 🗄️  Creating database service...
ibmcloud service quantum-fraud-db >nul 2>&1
if errorlevel 1 (
    ibmcloud service create cloudantNoSQLDB Lite quantum-fraud-db
) else (
    echo    Database service already exists
)

REM Create cache service if it doesn't exist
echo ⚡ Creating cache service...
ibmcloud service quantum-fraud-cache >nul 2>&1
if errorlevel 1 (
    ibmcloud service create rediscloud 30mb quantum-fraud-cache
) else (
    echo    Cache service already exists
)

REM Deploy application
echo 📦 Deploying application...
ibmcloud app push quantum-fraud-detection

REM Bind services
echo 🔗 Binding services...
ibmcloud service bind quantum-fraud-detection quantum-fraud-db
ibmcloud service bind quantum-fraud-detection quantum-fraud-cache

REM Set environment variables
echo ⚙️  Setting environment variables...
if defined IBMQ_TOKEN (
    ibmcloud app env-set quantum-fraud-detection IBMQ_TOKEN=%IBMQ_TOKEN%
) else (
    echo ⚠️  IBMQ_TOKEN not set. Please set it manually:
    echo    ibmcloud app env-set quantum-fraud-detection IBMQ_TOKEN=your_token
)

ibmcloud app env-set quantum-fraud-detection FLASK_ENV=production
ibmcloud app env-set quantum-fraud-detection SECRET_KEY=your-secret-key-here

REM Restart application
echo 🔄 Restarting application...
ibmcloud app restart quantum-fraud-detection

REM Wait for application to start
echo ⏳ Waiting for application to start...
timeout /t 30 /nobreak >nul

REM Check application status
echo 📊 Checking application status...
ibmcloud app show quantum-fraud-detection

echo.
echo 🎉 Deployment complete!
echo 🌐 Application URL: https://quantum-fraud-detection.us-south.cf.appdomain.cloud
echo 📊 Dashboard: https://quantum-fraud-detection.us-south.cf.appdomain.cloud/dashboard
echo 🧪 Test Transaction: https://quantum-fraud-detection.us-south.cf.appdomain.cloud/test
echo 📁 CSV Upload: https://quantum-fraud-detection.us-south.cf.appdomain.cloud/csv
echo.
echo 🔗 Useful commands:
echo    ibmcloud app logs quantum-fraud-detection
echo    ibmcloud app scale quantum-fraud-detection -i 3
echo    ibmcloud app delete quantum-fraud-detection

pause



