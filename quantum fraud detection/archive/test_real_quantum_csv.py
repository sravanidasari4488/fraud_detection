#!/usr/bin/env python3
"""
Test REAL QUANTUM CSV ANALYSIS Endpoint
Tests the new quantum CSV analysis using advanced quantum circuits
"""

import requests
import pandas as pd
import io
import time

def create_test_csv():
    """Create a test CSV with various transaction types"""
    test_data = []
    
    # Normal transactions
    for i in range(50):
        test_data.append({
            'amount': 1000 + i * 100,
            'location': 'Mumbai',
            'merchant': 'Grocery Store',
            'user_age': 35,
            'hour': 14
        })
    
    # High amount transactions
    for i in range(20):
        test_data.append({
            'amount': 75000 + i * 5000,
            'location': 'Mumbai',
            'merchant': 'Bank Transfer',
            'user_age': 35,
            'hour': 14
        })
    
    # Offshore transactions
    for i in range(15):
        test_data.append({
            'amount': 25000 + i * 2000,
            'location': 'Dubai',
            'merchant': 'Bank Transfer',
            'user_age': 35,
            'hour': 14
        })
    
    # Crypto transactions
    for i in range(10):
        test_data.append({
            'amount': 15000 + i * 1000,
            'location': 'Mumbai',
            'merchant': 'Crypto Exchange',
            'user_age': 35,
            'hour': 14
        })
    
    # Late night transactions
    for i in range(5):
        test_data.append({
            'amount': 5000 + i * 500,
            'location': 'Mumbai',
            'merchant': 'Online Casino',
            'user_age': 35,
            'hour': 2
        })
    
    # Zero amount transactions
    for i in range(10):
        test_data.append({
            'amount': 0,
            'location': 'Mumbai',
            'merchant': 'Peer Transfer' if i % 2 == 0 else 'Grocery Store',
            'user_age': 35,
            'hour': 14
        })
    
    return pd.DataFrame(test_data)

def test_real_quantum_csv_analysis():
    """Test the REAL QUANTUM CSV ANALYSIS endpoint"""
    print("🧠 TESTING REAL QUANTUM CSV ANALYSIS")
    print("=" * 50)
    
    # Create test CSV
    df = create_test_csv()
    print(f"📊 Created test CSV with {len(df)} transactions")
    
    # Save to CSV string
    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)
    csv_content = csv_buffer.getvalue()
    
    # Prepare file for upload
    files = {
        'file': ('test_transactions.csv', csv_content, 'text/csv')
    }
    
    try:
        print("🚀 Sending to REAL QUANTUM BACKEND...")
        start_time = time.time()
        
        response = requests.post(
            'http://localhost:5000/api/quantum-csv-analysis',
            files=files,
            timeout=30
        )
        
        end_time = time.time()
        
        if response.status_code == 200:
            data = response.json()
            
            if data['status'] == 'success':
                summary = data['summary']
                results = data['results']
                
                print("✅ REAL QUANTUM ANALYSIS SUCCESSFUL!")
                print(f"⏱️  Processing Time: {end_time - start_time:.2f}s")
                print(f"📊 Total Transactions: {summary['total_transactions']}")
                print(f"🔴 Fraud: {summary['fraud_count']}")
                print(f"🟡 Suspicious: {summary['suspicious_count']}")
                print(f"🟠 High Risk: {summary['high_risk_count']}")
                print(f"🟢 Normal: {summary['normal_count']}")
                print(f"⚛️  Quantum Accuracy: {summary['quantum_accuracy']}")
                
                # Show some sample results
                print("\n📋 SAMPLE QUANTUM RESULTS:")
                for i, result in enumerate(results[:5]):
                    analysis = result['analysis']
                    print(f"  {i+1}. Amount: ₹{analysis['amount']:,} | "
                          f"Location: {analysis['location']} | "
                          f"Merchant: {analysis['merchant']} | "
                          f"Status: {analysis['fraudStatus']} | "
                          f"Quantum Score: {analysis['quantumScore']:.3f}")
                
                return True
            else:
                print(f"❌ Analysis failed: {data.get('error', 'Unknown error')}")
                return False
        else:
            print(f"❌ HTTP Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    success = test_real_quantum_csv_analysis()
    if success:
        print("\n🎉 REAL QUANTUM CSV ANALYSIS TEST PASSED!")
    else:
        print("\n💥 REAL QUANTUM CSV ANALYSIS TEST FAILED!")
