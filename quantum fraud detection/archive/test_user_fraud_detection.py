#!/usr/bin/env python3
"""
Test script to verify user fraud detection functionality
"""

import requests
import json
import time

def test_user_fraud_detection():
    """Test the user fraud detection system"""
    
    print("🧪 Testing User Fraud Detection System...")
    print("=" * 60)
    
    # Test 1: Generate user fraud scenario
    print("1. Generating 20 users with 5 hidden fraudsters...")
    try:
        response = requests.post(
            "http://localhost:5000/api/user-fraud-detection/generate",
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            results = data['results']
            
            print("✅ User fraud scenario generated successfully!")
            print(f"   Total Users: {results['total_users']}")
            print(f"   Fraudsters Detected: {results['fraudsters_detected']}")
            print(f"   Fraud Transactions: {results['fraud_transactions']}")
            print(f"   Total Transactions: {results['total_transactions']}")
            print(f"   Fraud Detection Rate: {results['fraud_detection_rate']:.1f}%")
            print(f"   Quantum Accuracy: {results['quantum_accuracy']:.1f}%")
            
            # Show fraudsters found
            print(f"\n🎯 Fraudsters Found ({len(results['fraudsters_found'])}):")
            for i, fraud in enumerate(results['fraudsters_found'], 1):
                print(f"   {i}. {fraud['user_name']} ({fraud['user_id']})")
                print(f"      Pattern: {fraud['fraud_pattern']}")
                print(f"      Fraud Ratio: {(fraud['fraud_transactions'] / fraud['total_transactions'] * 100):.1f}%")
                print(f"      Avg Quantum Score: {fraud['avg_quantum_score']*100:.1f}%")
                print(f"      Reasons: {', '.join(fraud['fraud_reasons'])}")
                print()
            
        else:
            print(f"❌ Failed to generate user fraud scenario: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Error generating user fraud scenario: {e}")
        return
    
    # Test 2: Download CSV
    print("2. Testing CSV download...")
    try:
        response = requests.post(
            "http://localhost:5000/api/user-fraud-detection/download",
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ CSV download successful!")
            print(f"   Filename: {data['filename']}")
            print(f"   Transaction count: {data['count']}")
            
            # Show first few lines of CSV data
            csv_lines = data['data'].split('\n')
            print("\n📄 First few lines of CSV data:")
            for i, line in enumerate(csv_lines[:3]):  # Show first 3 lines
                print(f"   Line {i+1}: {line}")
            
        else:
            print(f"❌ Failed to download CSV: {response.status_code}")
    except Exception as e:
        print(f"❌ Error downloading CSV: {e}")
    
    print("=" * 60)
    print("🎉 User fraud detection test completed!")

if __name__ == "__main__":
    test_user_fraud_detection()
