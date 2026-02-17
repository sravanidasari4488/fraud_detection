import requests
import json

def test_frontend_data_structure():
    """Test the data structure that frontend should receive"""
    
    # Get data from your backend
    r = requests.post('http://localhost:5000/api/user-fraud-detection/generate', 
                     headers={'Content-Type': 'application/json'})
    
    data = r.json()
    
    print("🔍 FRONTEND DATA STRUCTURE TEST")
    print("=" * 60)
    
    print(f"✅ Response received successfully!")
    print(f"📊 Response keys: {list(data.keys())}")
    
    if 'results' in data:
        results = data['results']
        print(f"📋 Results keys: {list(results.keys())}")
        
        # Check for detailed_transaction_analysis
        if 'detailed_transaction_analysis' in results:
            detailed = results['detailed_transaction_analysis']
            print(f"✅ Detailed Transaction Analysis Found!")
            print(f"📊 Detailed analysis keys: {list(detailed.keys())}")
            
            if 'overall_statistics' in detailed:
                stats = detailed['overall_statistics']
                print(f"📈 Overall Statistics:")
                print(f"   • Total Transactions: {stats.get('total_transactions', 'N/A')}")
                print(f"   • Total Fraud Transactions: {stats.get('total_fraud_transactions', 'N/A')}")
                print(f"   • Overall Fraud Rate: {stats.get('overall_fraud_rate', 'N/A')}%")
            
            if 'top_users_by_fraud_count' in detailed:
                users = detailed['top_users_by_fraud_count']
                print(f"👥 Top Users Count: {len(users)}")
                if users:
                    first_user = users[0]
                    print(f"📋 First user keys: {list(first_user.keys())}")
                    print(f"👤 First user: {first_user.get('user_name', 'N/A')}")
                    print(f"🔢 Fraud transactions: {first_user.get('fraud_transactions', 'N/A')}")
        else:
            print(f"❌ detailed_transaction_analysis NOT found in results")
            print(f"🔍 Available keys in results: {list(results.keys())}")
    else:
        print(f"❌ 'results' key not found in response")
    
    print(f"\n📄 Full response structure preview:")
    print(json.dumps(data, indent=2)[:1000] + "...")

if __name__ == "__main__":
    test_frontend_data_structure()
