#!/usr/bin/env python3
"""
Test script to generate multiple transactions and verify fraud detection accuracy
"""

import requests
import json
import time
import random

def test_fraud_detection():
    """Test the fraud detection system with various transaction types"""
    
    # Test transactions with different risk levels
    test_transactions = [
        # High-risk transactions (should trigger FRAUD/HIGH_RISK)
        {
            "amount": 15000000,  # 15M INR
            "location": "Cayman Islands",
            "merchant": "Offshore Bank",
            "user_age": 23,
            "hour": 2,
            "transaction_type": "CRYPTO"
        },
        {
            "amount": 8000000,  # 8M INR
            "location": "Mauritius",
            "merchant": "Online Casino",
            "user_age": 19,
            "hour": 1,
            "transaction_type": "CRYPTO"
        },
        {
            "amount": 12000000,  # 12M INR
            "location": "Panama",
            "merchant": "Cryptocurrency Exchange",
            "user_age": 68,
            "hour": 3,
            "transaction_type": "CRYPTO"
        },
        
        # Medium-risk transactions (should trigger SUSPICIOUS)
        {
            "amount": 5000000,  # 5M INR
            "location": "Cayman Islands",
            "merchant": "Regular Store",
            "user_age": 30,
            "hour": 14,
            "transaction_type": "CREDIT_CARD"
        },
        {
            "amount": 3000000,  # 3M INR
            "location": "New York",
            "merchant": "Online Casino",
            "user_age": 25,
            "hour": 4,
            "transaction_type": "CREDIT_CARD"
        },
        
        # Low-risk transactions (should be NORMAL)
        {
            "amount": 100000,  # 100K INR
            "location": "New York",
            "merchant": "Regular Store",
            "user_age": 35,
            "hour": 14,
            "transaction_type": "CREDIT_CARD"
        },
        {
            "amount": 50000,  # 50K INR
            "location": "London",
            "merchant": "Coffee Shop",
            "user_age": 40,
            "hour": 12,
            "transaction_type": "CREDIT_CARD"
        }
    ]
    
    fraud_count = 0
    high_risk_count = 0
    suspicious_count = 0
    normal_count = 0
    
    print("🧪 Testing Fraud Detection System...")
    print("=" * 60)
    
    for i, transaction in enumerate(test_transactions, 1):
        try:
            response = requests.post(
                "http://localhost:5000/api/detect",
                json=transaction,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                fraud_status = result.get("fraud_status", "UNKNOWN")
                final_score = result.get("final_score", 0)
                quantum_score = result.get("quantum_score", 0)
                
                # Count fraud types
                if fraud_status == "FRAUD":
                    fraud_count += 1
                elif fraud_status == "HIGH_RISK":
                    high_risk_count += 1
                elif fraud_status == "SUSPICIOUS":
                    suspicious_count += 1
                else:
                    normal_count += 1
                
                print(f"Transaction {i}:")
                print(f"  Amount: ₹{transaction['amount']:,}")
                print(f"  Location: {transaction['location']}")
                print(f"  Merchant: {transaction['merchant']}")
                print(f"  Status: {fraud_status}")
                print(f"  Final Score: {final_score:.3f}")
                print(f"  Quantum Score: {quantum_score:.3f}")
                print()
                
            else:
                print(f"❌ Error processing transaction {i}: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Exception processing transaction {i}: {e}")
        
        time.sleep(0.5)  # Small delay between requests
    
    print("=" * 60)
    print("📊 Fraud Detection Results:")
    print(f"  FRAUD: {fraud_count}")
    print(f"  HIGH_RISK: {high_risk_count}")
    print(f"  SUSPICIOUS: {suspicious_count}")
    print(f"  NORMAL: {normal_count}")
    print(f"  Total: {len(test_transactions)}")
    
    total_fraud = fraud_count + high_risk_count + suspicious_count
    fraud_rate = (total_fraud / len(test_transactions)) * 100
    
    print(f"  Overall Fraud Rate: {fraud_rate:.1f}%")
    
    # Check if fraud detection is working
    if fraud_rate > 50:
        print("✅ Fraud detection is working well - detecting high-risk transactions!")
    elif fraud_rate > 30:
        print("⚠️ Fraud detection is moderately sensitive")
    else:
        print("❌ Fraud detection may be too conservative")

if __name__ == "__main__":
    test_fraud_detection()


