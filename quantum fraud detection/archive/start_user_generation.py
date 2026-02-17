#!/usr/bin/env python3
"""
Startup script for User Generation System with Quantum Fraud Detection
"""

import sys
import os
import subprocess
import time

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = ['flask', 'flask-cors', 'numpy', 'pandas']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Install missing packages with:")
        print(f"   pip install {' '.join(missing_packages)}")
        return False
    
    return True

def main():
    """Main startup function"""
    print("🚀 Starting User Generation System with Quantum Fraud Detection")
    print("="*70)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check if required files exist
    required_files = [
        'user_generation_system.py',
        'user_generation_server.py',
        'user_generation_frontend.html'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        print("\n💡 Please ensure all files are in the current directory")
        sys.exit(1)
    
    print("✅ All dependencies and files found")
    print("\n📋 System Features:")
    print("   • Generate 20 users with random Indian names")
    print("   • Randomly select 5 users as fraudsters (different each time)")
    print("   • Create user-to-user transactions for all users")
    print("   • Quantum AI analysis to detect fraud patterns")
    print("   • Beautiful frontend interface with real-time results")
    print("   • Detailed fraud explanations and risk analysis")
    print("   • Export results to JSON format")
    
    print("\n🌐 Starting server...")
    print("   Frontend will be available at: http://localhost:5000")
    print("   Press Ctrl+C to stop the server")
    print("="*70)
    
    try:
        # Start the Flask server
        subprocess.run([sys.executable, 'user_generation_server.py'])
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
