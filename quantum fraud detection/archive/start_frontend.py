#!/usr/bin/env python3
"""
🏆 React Frontend Starter for Quantum Fraud Detection
Installs dependencies and starts the modern React/TypeScript frontend
"""

import subprocess
import sys
import os
import webbrowser
import time
from pathlib import Path

def print_banner():
    print("🏆 QUANTUM FRAUD DETECTION - REACT FRONTEND")
    print("=" * 60)
    print("🎨 Modern React/TypeScript Dashboard")
    print("📊 Real-time Charts & Metrics")
    print("🔬 Interactive Quantum Visualizations")
    print("📁 CSV Upload & Analysis")
    print("⚙️  Advanced Settings Panel")
    print("=" * 60)

def check_node_installed():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js found: {result.stdout.strip()}")
            return True
        else:
            return False
    except FileNotFoundError:
        return False

def check_npm_installed():
    """Check if npm is installed"""
    try:
        result = subprocess.run(['npm', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ npm found: {result.stdout.strip()}")
            return True
        else:
            return False
    except FileNotFoundError:
        return False

def install_dependencies():
    """Install npm dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call(['npm', 'install'], cwd=Path(__file__).parent)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def start_development_server():
    """Start the Vite development server"""
    print("\n🚀 Starting React development server...")
    try:
        # Start the server in the background
        process = subprocess.Popen(
            ['npm', 'run', 'dev'],
            cwd=Path(__file__).parent,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a bit for the server to start
        time.sleep(3)
        
        # Check if the process is still running
        if process.poll() is None:
            print("✅ React development server started!")
            print("🌐 Frontend available at: http://localhost:3000")
            print("🔗 Backend should be running at: http://localhost:5000")
            print("\n📋 Next steps:")
            print("1. Make sure your backend is running: python quantum_fraud_detection_working.py")
            print("2. Open http://localhost:3000 in your browser")
            print("3. Explore the different tabs: Dashboard, Test Transaction, CSV Upload, Settings")
            print("\n🛑 Press Ctrl+C to stop the server")
            
            # Open browser
            time.sleep(2)
            webbrowser.open('http://localhost:3000')
            
            try:
                # Keep the process running
                process.wait()
            except KeyboardInterrupt:
                print("\n🛑 Stopping development server...")
                process.terminate()
                process.wait()
                print("✅ Server stopped")
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Server failed to start:")
            print(f"stdout: {stdout}")
            print(f"stderr: {stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False

def main():
    """Main function"""
    print_banner()
    
    # Check Node.js
    if not check_node_installed():
        print("❌ Node.js is not installed!")
        print("Please install Node.js from https://nodejs.org/")
        print("Then run this script again.")
        return False
    
    # Check npm
    if not check_npm_installed():
        print("❌ npm is not installed!")
        print("Please install npm (usually comes with Node.js)")
        print("Then run this script again.")
        return False
    
    # Check if package.json exists
    if not os.path.exists('package.json'):
        print("❌ package.json not found!")
        print("Make sure you're in the correct directory with the React frontend files.")
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Start development server
    return start_development_server()

if __name__ == "__main__":
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n🛑 Script interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        sys.exit(1)


