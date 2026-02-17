import requests
import json

def test_detailed_transaction_analysis():
    """Test the detailed transaction analysis from the backend"""
    
    # Get data from your backend
    r = requests.post('http://localhost:5000/api/user-fraud-detection/generate', 
                     headers={'Content-Type': 'application/json'})
    
    data = r.json()
    
    print("🔍 DETAILED TRANSACTION ANALYSIS TEST")
    print("=" * 60)
    
    if 'detailed_transaction_analysis' in data['results']:
        detailed = data['results']['detailed_transaction_analysis']
        
        print(f"✅ Detailed Transaction Analysis Found!")
        print(f"📊 Overall Statistics:")
        print(f"   • Total Transactions: {detailed['overall_statistics']['total_transactions']}")
        print(f"   • Total Fraud Transactions: {detailed['overall_statistics']['total_fraud_transactions']}")
        print(f"   • Total Suspicious Transactions: {detailed['overall_statistics']['total_suspicious_transactions']}")
        print(f"   • Overall Fraud Rate: {detailed['overall_statistics']['overall_fraud_rate']:.1f}%")
        
        print(f"\n🔴 Top Users by Fraud Count:")
        for i, user in enumerate(detailed['top_users_by_fraud_count'][:5], 1):
            print(f"\n{i}. {user['user_name']}")
            print(f"   📊 Transactions: {user['total_transactions']} total, {user['fraud_transactions']} fraud ({user['fraud_rate_percentage']:.1f}%)")
            print(f"   💰 Total Amount: ₹{user['total_amount']:,.0f}")
            print(f"   🧠 Quantum Score: {user['avg_quantum_score']*100:.1f}%")
            print(f"   🚨 Fraud Level: {user['fraud_level']}")
            print(f"   📋 Sample Transaction IDs: {user['sample_fraud_transaction_ids'][:3]}...")
            
            if user['fraud_reasons']:
                print(f"   🎯 Why More Fraud:")
                for reason in user['fraud_reasons'][:2]:  # Show first 2 reasons
                    print(f"      • {reason}")
        
        print(f"\n✅ DETAILED ANALYSIS INTEGRATION SUCCESSFUL!")
        print(f"🎯 Backend now provides comprehensive transaction analysis")
        print(f"📈 Frontend can now display detailed fraud patterns")
        
    else:
        print("❌ Detailed Transaction Analysis not found in response")
        print("Available keys:", list(data['results'].keys()))

if __name__ == "__main__":
    test_detailed_transaction_analysis()
