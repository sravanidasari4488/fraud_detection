#!/usr/bin/env python3
"""
Test script to generate a single transaction and verify data structure
"""

import requests
import json

def test_single_transaction():
    """Test generating a single transaction"""
    
    print("🧪 Testing Single Transaction Generation...")
    print("=" * 50)
    
    # Test transaction data
    test_transaction = {
        "amount": 1000000,  # 1M INR
        "location": "Cayman Islands",
        "merchant": "Offshore Bank",
        "user_age": 25,
        "hour": 2,
        "transaction_type": "CRYPTO"
    }
    
    print(f"📤 Sending test transaction: {test_transaction}")
    
    try:
        response = requests.post(
            "http://localhost:5000/api/detect",
            json=test_transaction,
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Transaction processed successfully!")
            print(f"   Fraud Status: {result.get('fraud_status')}")
            print(f"   Quantum Score: {result.get('quantum_score')}")
            print(f"   Final Score: {result.get('final_score')}")
            print(f"   Processing Time: {result.get('processing_time')}")
            
            # Now test CSV download
            print("\n📥 Testing CSV download...")
            csv_response = requests.get("http://localhost:5000/api/transactions/download")
            
            if csv_response.status_code == 200:
                csv_data = csv_response.json()
                print(f"✅ CSV download successful! Count: {csv_data['count']}")
                
                # Show CSV content
                csv_lines = csv_data['data'].split('\n')
                print("\n📄 CSV Content:")
                for i, line in enumerate(csv_lines):
                    print(f"   Line {i+1}: {line}")
            else:
                print(f"❌ CSV download failed: {csv_response.status_code}")
                
        else:
            print(f"❌ Transaction processing failed: {response.status_code}")
            print(f"   Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_single_transaction()


