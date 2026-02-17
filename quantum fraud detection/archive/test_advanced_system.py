#!/usr/bin/env python3
"""
Test script for the Advanced Quantum Fraud Detection System
"""

import requests
import json
import time

def test_advanced_system():
    """Test the advanced quantum fraud detection system"""
    print("🧪 Testing Advanced Quantum Fraud Detection System...")
    
    base_url = "http://localhost:5000"
    
    # Test 1: Basic fraud detection
    print("\n1. Testing basic fraud detection...")
    test_transaction = {
        "amount": 75000,
        "location": "Cayman Islands",
        "merchant": "Offshore Bank",
        "user_balance": 150000,
        "user_age": 28,
        "hour": 2
    }
    
    try:
        response = requests.post(f"{base_url}/api/detect", json=test_transaction, timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success: {result}")
        else:
            print(f"❌ Error: Status {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Test 2: Blockchain analysis
    print("\n2. Testing blockchain analysis...")
    blockchain_data = {
        "tx_hash": "0x1234567890abcdef1234567890abcdef12345678",
        "chain": "ethereum"
    }
    
    try:
        response = requests.post(f"{base_url}/api/blockchain/analyze", json=blockchain_data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success: {result}")
        else:
            print(f"❌ Error: Status {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Test 3: Performance metrics
    print("\n3. Testing performance metrics...")
    try:
        response = requests.get(f"{base_url}/api/performance", timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success: {result}")
        else:
            print(f"❌ Error: Status {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    # Test 4: Dashboard data
    print("\n4. Testing dashboard data...")
    try:
        response = requests.get(f"{base_url}/api/dashboard", timeout=10)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success: Dashboard data retrieved")
            print(f"   Live transactions: {len(result.get('live_transactions', []))}")
            print(f"   Recent alerts: {len(result.get('recent_alerts', []))}")
        else:
            print(f"❌ Error: Status {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Exception: {e}")
    
    print("\n🎉 Testing completed!")

if __name__ == "__main__":
    test_advanced_system()
