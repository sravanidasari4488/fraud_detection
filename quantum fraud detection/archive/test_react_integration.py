#!/usr/bin/env python3
"""
Test script to verify React frontend integration with Flask backend
"""

import requests
import json
import time

def test_backend_health():
    """Test the health endpoint"""
    try:
        response = requests.get('http://localhost:5000/api/health')
        if response.status_code == 200:
            data = response.json()
            print("✅ Health check passed")
            print(f"   Status: {data['status']}")
            print(f"   User system available: {data['user_system_available']}")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_user_generation():
    """Test the user generation endpoint"""
    try:
        print("\n🔄 Testing user generation...")
        response = requests.post(
            'http://localhost:5000/api/user-fraud-detection/generate',
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            data = response.json()
            results = data.get('results', {})
            
            print("✅ User generation successful!")
            print(f"   Total users: {results.get('total_users', 0)}")
            print(f"   Total transactions: {results.get('total_transactions', 0)}")
            print(f"   Fraudsters detected: {results.get('fraudsters_detected', 0)}")
            print(f"   Fraud transactions: {results.get('fraud_transactions', 0)}")
            print(f"   Quantum accuracy: {results.get('quantum_accuracy', 0)}%")
            
            # Check if we have the expected data structure
            if results.get('fraudsters_found'):
                print(f"   Fraudsters found: {len(results['fraudsters_found'])}")
                for fraudster in results['fraudsters_found'][:3]:  # Show first 3
                    print(f"     - {fraudster['user_name']}: {fraudster['fraud_pattern']}")
            
            if results.get('all_transactions'):
                print(f"   Sample transaction: {results['all_transactions'][0]['user_name']} - ₹{results['all_transactions'][0]['amount']}")
            
            return True
        else:
            print(f"❌ User generation failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ User generation error: {e}")
        return False

def test_csv_download():
    """Test the CSV download endpoint"""
    try:
        print("\n🔄 Testing CSV download...")
        response = requests.post(
            'http://localhost:5000/api/user-fraud-detection/download',
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ CSV download successful!")
            print(f"   Filename: {data.get('filename', 'unknown')}")
            print(f"   Transaction count: {data.get('count', 0)}")
            print(f"   Data size: {len(data.get('data', ''))} characters")
            return True
        else:
            print(f"❌ CSV download failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ CSV download error: {e}")
        return False

def test_react_frontend_accessible():
    """Test if React frontend is accessible"""
    try:
        response = requests.get('http://localhost:3000')
        if response.status_code == 200:
            print("✅ React frontend is accessible")
            return True
        else:
            print(f"❌ React frontend not accessible: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ React frontend error: {e}")
        return False

def main():
    """Run all integration tests"""
    print("🚀 Testing React Frontend + Flask Backend Integration")
    print("=" * 60)
    
    # Test backend health
    health_ok = test_backend_health()
    
    # Test user generation
    generation_ok = test_user_generation()
    
    # Test CSV download
    download_ok = test_csv_download()
    
    # Test React frontend
    frontend_ok = test_react_frontend_accessible()
    
    print("\n" + "=" * 60)
    print("📊 Integration Test Results:")
    print(f"   Backend Health: {'✅ PASS' if health_ok else '❌ FAIL'}")
    print(f"   User Generation: {'✅ PASS' if generation_ok else '❌ FAIL'}")
    print(f"   CSV Download: {'✅ PASS' if download_ok else '❌ FAIL'}")
    print(f"   React Frontend: {'✅ PASS' if frontend_ok else '❌ FAIL'}")
    
    all_passed = health_ok and generation_ok and download_ok and frontend_ok
    
    if all_passed:
        print("\n🎉 All tests passed! Integration is working correctly.")
        print("\n📱 You can now:")
        print("   1. Open http://localhost:3000 in your browser")
        print("   2. Navigate to the 'User Fraud Detection' tab")
        print("   3. Click 'Generate & Find Fraudsters' to test the full functionality")
    else:
        print("\n⚠️  Some tests failed. Please check the server logs.")
    
    print("\n🔗 URLs:")
    print("   React Frontend: http://localhost:3000")
    print("   Flask Backend: http://localhost:5000")

if __name__ == "__main__":
    main()
