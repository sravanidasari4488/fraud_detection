import requests
import json

# Test the API endpoint
r = requests.post('http://localhost:5000/api/user-fraud-detection/generate', 
                 headers={'Content-Type': 'application/json'})

print('Status:', r.status_code)
data = r.json()

print('Total Users:', data['results']['total_users'])
print('Total Transactions:', len(data['results']['all_transactions']))
print('Fraudsters Detected:', data['results']['fraudsters_detected'])

# Show sample transactions
print('\n=== SAMPLE TRANSACTIONS ===')
for i, tx in enumerate(data['results']['all_transactions'][:5]):
    print(f"\nTransaction {i+1}:")
    print(f"  {tx['sender_name']} → {tx['receiver_name']}")
    print(f"  Amount: ₹{tx['amount']:,.2f}")
    print(f"  Type: {tx['merchant']}")
    print(f"  Location: {tx['location']}")
    print(f"  Status: {tx['fraud_status']}")
    print(f"  Quantum Score: {tx['quantum_score']*100:.1f}%")
    print(f"  Is Fraudster: {tx['is_actual_fraudster']}")

# Show fraudsters
print('\n=== FRAUDSTERS DETECTED ===')
for fraud in data['results']['fraudsters_found']:
    print(f"\n🔴 {fraud.get('user_name', fraud.get('name', 'Unknown'))}:")
    print(f"   Location: {fraud.get('location', 'Unknown')}")
    print(f"   Balance: ₹{fraud.get('balance', 0):,}")
    print(f"   Total Transactions: {fraud.get('total_transactions', 0)}")
    print(f"   Fraud Transactions: {fraud.get('fraud_transactions', 0)}")
    print(f"   Risk Score: {fraud.get('risk_score', 0)*100:.1f}%")
    print(f"   Pattern: {fraud.get('fraud_pattern', 'Unknown')}")
