import requests
import json
from collections import defaultdict

def analyze_all_transactions():
    """Analyze all 1000 transactions to identify the 5 fraudsters"""
    
    # Get the data from API
    r = requests.post('http://localhost:5000/api/user-fraud-detection/generate', 
                     headers={'Content-Type': 'application/json'})
    
    data = r.json()
    transactions = data['results']['all_transactions']
    
    print("🔍 ANALYZING ALL 1000 TRANSACTIONS TO IDENTIFY FRAUDSTERS")
    print("=" * 70)
    
    # Analyze each user's transaction patterns
    user_analysis = defaultdict(lambda: {
        'total_transactions': 0,
        'fraud_transactions': 0,
        'suspicious_transactions': 0,
        'total_amount': 0,
        'avg_quantum_score': 0,
        'high_amount_txs': 0,
        'offshore_txs': 0,
        'crypto_txs': 0,
        'late_night_txs': 0,
        'risk_score': 0,
        'fraud_reasons': []
    })
    
    # Process all transactions
    for tx in transactions:
        sender = tx['sender_name']
        user_analysis[sender]['total_transactions'] += 1
        user_analysis[sender]['total_amount'] += tx['amount']
        
        # Count fraud indicators
        if tx['fraud_status'] == 'FRAUD':
            user_analysis[sender]['fraud_transactions'] += 1
        elif tx['fraud_status'] == 'SUSPICIOUS':
            user_analysis[sender]['suspicious_transactions'] += 1
            
        # Track quantum scores
        user_analysis[sender]['avg_quantum_score'] += tx['quantum_score']
        
        # Track suspicious patterns
        if tx['amount'] > 50000:  # High amount threshold
            user_analysis[sender]['high_amount_txs'] += 1
            
        if tx['location'] in ['Dubai', 'Moscow', 'Singapore', 'Hong Kong', 'Cayman Islands']:
            user_analysis[sender]['offshore_txs'] += 1
            
        if any(risk in tx['merchant'] for risk in ['Crypto', 'Casino', 'Gambling']):
            user_analysis[sender]['crypto_txs'] += 1
            
        if tx['hour'] in [0, 1, 2, 3, 4, 5, 23]:
            user_analysis[sender]['late_night_txs'] += 1
    
    # Calculate averages and risk scores
    for user, analysis in user_analysis.items():
        if analysis['total_transactions'] > 0:
            analysis['avg_quantum_score'] /= analysis['total_transactions']
            
            # Calculate risk score based on multiple factors
            risk_score = 0
            fraud_reasons = []
            
            # High fraud transaction rate
            fraud_rate = analysis['fraud_transactions'] / analysis['total_transactions']
            if fraud_rate > 0.3:
                risk_score += 0.3
                fraud_reasons.append(f"High fraud rate: {fraud_rate*100:.1f}%")
            
            # High suspicious transaction rate
            suspicious_rate = analysis['suspicious_transactions'] / analysis['total_transactions']
            if suspicious_rate > 0.2:
                risk_score += 0.2
                fraud_reasons.append(f"High suspicious rate: {suspicious_rate*100:.1f}%")
            
            # High quantum score
            if analysis['avg_quantum_score'] > 0.6:
                risk_score += 0.25
                fraud_reasons.append(f"High quantum score: {analysis['avg_quantum_score']*100:.1f}%")
            
            # Offshore transactions
            offshore_rate = analysis['offshore_txs'] / analysis['total_transactions']
            if offshore_rate > 0.15:
                risk_score += 0.2
                fraud_reasons.append(f"Offshore transactions: {offshore_rate*100:.1f}%")
            
            # Crypto/Gambling transactions
            crypto_rate = analysis['crypto_txs'] / analysis['total_transactions']
            if crypto_rate > 0.1:
                risk_score += 0.2
                fraud_reasons.append(f"Crypto/Gambling transactions: {crypto_rate*100:.1f}%")
            
            # Late night transactions
            late_night_rate = analysis['late_night_txs'] / analysis['total_transactions']
            if late_night_rate > 0.2:
                risk_score += 0.15
                fraud_reasons.append(f"Late night transactions: {late_night_rate*100:.1f}%")
            
            analysis['risk_score'] = min(risk_score, 1.0)
            analysis['fraud_reasons'] = fraud_reasons
    
    # Sort users by risk score (highest first)
    sorted_users = sorted(user_analysis.items(), key=lambda x: x[1]['risk_score'], reverse=True)
    
    print(f"📊 ANALYSIS RESULTS - TOP 10 USERS BY RISK SCORE:")
    print("-" * 70)
    
    # Show top 10 users
    for i, (user, analysis) in enumerate(sorted_users[:10], 1):
        print(f"\n{i}. {user}")
        print(f"   Risk Score: {analysis['risk_score']*100:.1f}%")
        print(f"   Total Transactions: {analysis['total_transactions']}")
        print(f"   Fraud Transactions: {analysis['fraud_transactions']} ({analysis['fraud_transactions']/analysis['total_transactions']*100:.1f}%)")
        print(f"   Suspicious Transactions: {analysis['suspicious_transactions']} ({analysis['suspicious_transactions']/analysis['total_transactions']*100:.1f}%)")
        print(f"   Average Quantum Score: {analysis['avg_quantum_score']*100:.1f}%")
        print(f"   Total Amount: ₹{analysis['total_amount']:,.0f}")
        print(f"   High Amount TXs: {analysis['high_amount_txs']}")
        print(f"   Offshore TXs: {analysis['offshore_txs']}")
        print(f"   Crypto/Gambling TXs: {analysis['crypto_txs']}")
        print(f"   Late Night TXs: {analysis['late_night_txs']}")
        
        if analysis['fraud_reasons']:
            print(f"   🚨 Fraud Indicators:")
            for reason in analysis['fraud_reasons']:
                print(f"      • {reason}")
    
    # Identify the 5 fraudsters (highest risk scores)
    fraudsters = sorted_users[:5]
    
    print(f"\n🔴 IDENTIFIED FRAUDSTERS (TOP 5 BY RISK SCORE):")
    print("=" * 70)
    
    for i, (fraudster, analysis) in enumerate(fraudsters, 1):
        print(f"\n{i}. {fraudster}")
        print(f"   🎯 Risk Score: {analysis['risk_score']*100:.1f}%")
        print(f"   📊 Transaction Summary:")
        print(f"      • Total: {analysis['total_transactions']} transactions")
        print(f"      • Fraud: {analysis['fraud_transactions']} ({analysis['fraud_transactions']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • Suspicious: {analysis['suspicious_transactions']} ({analysis['suspicious_transactions']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • Normal: {analysis['total_transactions'] - analysis['fraud_transactions'] - analysis['suspicious_transactions']}")
        print(f"   💰 Total Amount: ₹{analysis['total_amount']:,.0f}")
        print(f"   🧠 Average Quantum Score: {analysis['avg_quantum_score']*100:.1f}%")
        
        if analysis['fraud_reasons']:
            print(f"   🚨 Primary Fraud Indicators:")
            for reason in analysis['fraud_reasons']:
                print(f"      • {reason}")
    
    print(f"\n✅ ANALYSIS COMPLETE!")
    print(f"📈 Based on analysis of {len(transactions)} transactions:")
    print(f"   • Identified {len(fraudsters)} fraudsters")
    print(f"   • Average fraud rate: {sum(f[1]['fraud_transactions'] for f in fraudsters) / sum(f[1]['total_transactions'] for f in fraudsters) * 100:.1f}%")
    print(f"   • Total fraud transactions: {sum(f[1]['fraud_transactions'] for f in fraudsters)}")
    
    return fraudsters

if __name__ == "__main__":
    analyze_all_transactions()
