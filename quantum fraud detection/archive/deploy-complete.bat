@echo off
echo 🚀 Complete Quantum Fraud Detection Deployment
echo ==============================================
echo.
echo This script will deploy:
echo 🔧 Backend: IBM Cloud Foundry
echo 🌐 Frontend: Vercel (via GitHub)
echo.

REM Check if IBM Cloud CLI is installed
ibmcloud --version >nul 2>&1
if errorlevel 1 (
    echo ❌ IBM Cloud CLI not found. Installing...
    winget install IBM.CloudCLI
    echo ✅ IBM Cloud CLI installed. Please restart this script.
    pause
    exit /b 1
)

REM Check if logged in to IBM Cloud
ibmcloud account show >nul 2>&1
if errorlevel 1 (
    echo 🔐 Please login to IBM Cloud...
    ibmcloud login
)

REM Deploy Backend to IBM Cloud
echo.
echo 🏗️  Step 1: Deploying Backend to IBM Cloud...
echo ==============================================
call deploy.bat

REM Get backend URL
for /f "tokens=*" %%i in ('ibmcloud app show quantum-fraud-detection --json ^| findstr "url"') do (
    set BACKEND_URL=%%i
)

echo.
echo ✅ Backend deployed successfully!
echo 🔧 Backend URL: %BACKEND_URL%

REM Update frontend configuration
echo.
echo 🔧 Step 2: Updating Frontend Configuration...
echo ==============================================

REM Update API configuration with backend URL
echo Updating API configuration...
powershell -Command "(Get-Content 'src/config/api.ts') -replace 'quantum-fraud-detection.us-south.cf.appdomain.cloud', '%BACKEND_URL%' | Set-Content 'src/config/api.ts'"

REM Check if git is available
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git not found. Please install Git first.
    echo Download from: https://git-scm.com/downloads
    pause
    exit /b 1
)

REM Check if repository is initialized
if not exist ".git" (
    echo 🔧 Initializing Git repository...
    git init
    git add .
    git commit -m "Initial commit"
)

REM Check if remote is configured
git remote -v >nul 2>&1
if errorlevel 1 (
    echo.
    echo 📁 Step 3: GitHub Repository Setup
    echo ==================================
    echo Please create a GitHub repository and add it as remote:
    echo.
    echo 1. Go to https://github.com/new
    echo 2. Create a new repository named 'quantum-fraud-detection'
    echo 3. Run: git remote add origin https://github.com/YOUR_USERNAME/quantum-fraud-detection.git
    echo.
    set /p GITHUB_REPO="Enter your GitHub repository URL: "
    git remote add origin %GITHUB_REPO%
)

REM Push to GitHub
echo.
echo 📤 Step 4: Pushing to GitHub...
echo ================================
git add .
git commit -m "Deploy to Vercel - Backend: %BACKEND_URL%"
git push origin main

REM Deploy to Vercel
echo.
echo 🚀 Step 5: Deploying Frontend to Vercel...
echo ==========================================

REM Check if Vercel CLI is installed
vercel --version >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing Vercel CLI...
    npm install -g vercel
)

REM Check if logged in to Vercel
vercel whoami >nul 2>&1
if errorlevel 1 (
    echo 🔐 Please login to Vercel...
    vercel login
)

REM Deploy to Vercel
echo 🚀 Deploying to Vercel...
vercel --prod

echo.
echo 🎉 Deployment Complete!
echo ======================
echo.
echo 🔧 Backend (IBM Cloud): %BACKEND_URL%
echo 🌐 Frontend (Vercel): Check the URL above
echo.
echo 📋 Next Steps:
echo 1. Test the frontend-backend connection
echo 2. Share the Vercel URL with others
echo 3. Monitor both deployments
echo.
echo 🔗 Useful Commands:
echo   Backend logs: ibmcloud app logs quantum-fraud-detection
echo   Backend status: ibmcloud app show quantum-fraud-detection
echo   Frontend logs: vercel logs
echo.
pause
