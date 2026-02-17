import requests
import json
from collections import defaultdict

def detailed_fraud_transaction_analysis():
    """Detailed analysis of fraud transactions by user with explanations"""
    
    # Get data from your backend
    r = requests.post('http://localhost:5000/api/user-fraud-detection/generate', 
                     headers={'Content-Type': 'application/json'})
    
    data = r.json()
    transactions = data['results']['all_transactions']
    comprehensive = data['results']['comprehensive_analysis']
    
    print("🔍 DETAILED FRAUD TRANSACTION ANALYSIS")
    print("=" * 80)
    
    # Analyze all users and their transaction patterns
    user_transaction_analysis = defaultdict(lambda: {
        'total_transactions': 0,
        'fraud_transactions': 0,
        'suspicious_transactions': 0,
        'normal_transactions': 0,
        'transaction_ids': [],
        'fraud_transaction_ids': [],
        'suspicious_transaction_ids': [],
        'total_amount': 0,
        'fraud_amount': 0,
        'avg_quantum_score': 0,
        'fraud_patterns': {
            'offshore': 0,
            'crypto': 0,
            'late_night': 0,
            'high_amount': 0
        }
    })
    
    # Process all transactions
    for tx in transactions:
        sender = tx.get('sender_name', 'Unknown')
        tx_id = tx.get('transaction_id', 'Unknown')
        
        user_transaction_analysis[sender]['total_transactions'] += 1
        user_transaction_analysis[sender]['total_amount'] += tx.get('amount', 0)
        user_transaction_analysis[sender]['transaction_ids'].append(tx_id)
        user_transaction_analysis[sender]['avg_quantum_score'] += tx.get('quantum_score', 0)
        
        # Categorize transactions
        if tx.get('fraud_status') == 'FRAUD':
            user_transaction_analysis[sender]['fraud_transactions'] += 1
            user_transaction_analysis[sender]['fraud_amount'] += tx.get('amount', 0)
            user_transaction_analysis[sender]['fraud_transaction_ids'].append(tx_id)
        elif tx.get('fraud_status') == 'SUSPICIOUS':
            user_transaction_analysis[sender]['suspicious_transactions'] += 1
            user_transaction_analysis[sender]['suspicious_transaction_ids'].append(tx_id)
        else:
            user_transaction_analysis[sender]['normal_transactions'] += 1
        
        # Track fraud patterns
        if tx.get('location') in ['Dubai', 'Moscow', 'Singapore', 'Hong Kong', 'Cayman Islands']:
            user_transaction_analysis[sender]['fraud_patterns']['offshore'] += 1
        if any(risk in tx.get('merchant', '') for risk in ['Crypto', 'Casino', 'Gambling']):
            user_transaction_analysis[sender]['fraud_patterns']['crypto'] += 1
        if tx.get('hour', 0) in [0, 1, 2, 3, 4, 5, 23]:
            user_transaction_analysis[sender]['fraud_patterns']['late_night'] += 1
        if tx.get('amount', 0) > 50000:
            user_transaction_analysis[sender]['fraud_patterns']['high_amount'] += 1
    
    # Calculate averages
    for user, analysis in user_transaction_analysis.items():
        if analysis['total_transactions'] > 0:
            analysis['avg_quantum_score'] /= analysis['total_transactions']
    
    # Sort by fraud transaction count (highest first)
    sorted_users = sorted(user_transaction_analysis.items(), 
                         key=lambda x: x[1]['fraud_transactions'], reverse=True)
    
    print(f"📊 OVERALL TRANSACTION STATISTICS:")
    print(f"   • Total Transactions: {len(transactions)}")
    print(f"   • Total Fraud Transactions: {sum(u[1]['fraud_transactions'] for u in sorted_users)}")
    print(f"   • Total Suspicious Transactions: {sum(u[1]['suspicious_transactions'] for u in sorted_users)}")
    print(f"   • Overall Fraud Rate: {sum(u[1]['fraud_transactions'] for u in sorted_users) / len(transactions) * 100:.1f}%")
    
    print(f"\n🔴 FRAUD TRANSACTION RANKING (BY FRAUD COUNT):")
    print("-" * 80)
    
    for i, (user, analysis) in enumerate(sorted_users[:10], 1):
        print(f"\n{i}. {user}")
        print(f"   📊 TRANSACTION BREAKDOWN:")
        print(f"      • Total Transactions: {analysis['total_transactions']}")
        print(f"      • Fraud Transactions: {analysis['fraud_transactions']} ({analysis['fraud_transactions']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • Suspicious Transactions: {analysis['suspicious_transactions']} ({analysis['suspicious_transactions']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • Normal Transactions: {analysis['normal_transactions']} ({analysis['normal_transactions']/analysis['total_transactions']*100:.1f}%)")
        
        print(f"   💰 AMOUNT ANALYSIS:")
        print(f"      • Total Amount: ₹{analysis['total_amount']:,.0f}")
        print(f"      • Fraud Amount: ₹{analysis['fraud_amount']:,.0f} ({analysis['fraud_amount']/analysis['total_amount']*100:.1f}%)")
        print(f"      • Average Transaction: ₹{analysis['total_amount']/analysis['total_transactions']:,.0f}")
        
        print(f"   🧠 QUANTUM ANALYSIS:")
        print(f"      • Average Quantum Score: {analysis['avg_quantum_score']*100:.1f}%")
        
        print(f"   🚨 FRAUD PATTERNS DETECTED:")
        patterns = analysis['fraud_patterns']
        print(f"      • Offshore Transactions: {patterns['offshore']} ({patterns['offshore']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • Crypto/Gambling Transactions: {patterns['crypto']} ({patterns['crypto']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • Late Night Transactions: {patterns['late_night']} ({patterns['late_night']/analysis['total_transactions']*100:.1f}%)")
        print(f"      • High Amount Transactions: {patterns['high_amount']} ({patterns['high_amount']/analysis['total_transactions']*100:.1f}%)")
        
        # Show why this user has more fraud
        if analysis['fraud_transactions'] > 0:
            print(f"   🎯 WHY THIS USER HAS MORE FRAUD TRANSACTIONS:")
            fraud_rate = analysis['fraud_transactions'] / analysis['total_transactions']
            
            if fraud_rate >= 0.8:
                print(f"      • 🔴 EXTREME FRAUD: {fraud_rate*100:.1f}% of all transactions are fraudulent")
            elif fraud_rate >= 0.5:
                print(f"      • 🟠 HIGH FRAUD: {fraud_rate*100:.1f}% of all transactions are fraudulent")
            else:
                print(f"      • 🟡 MODERATE FRAUD: {fraud_rate*100:.1f}% of all transactions are fraudulent")
            
            if patterns['offshore'] > analysis['total_transactions'] * 0.2:
                print(f"      • 🌍 HIGH OFFSHORE ACTIVITY: {patterns['offshore']} transactions to risky locations")
            
            if patterns['crypto'] > analysis['total_transactions'] * 0.15:
                print(f"      • ₿ CRYPTO/GAMBLING FOCUS: {patterns['crypto']} suspicious merchant transactions")
            
            if patterns['late_night'] > analysis['total_transactions'] * 0.3:
                print(f"      • 🌙 LATE NIGHT PATTERN: {patterns['late_night']} transactions during suspicious hours")
            
            if patterns['high_amount'] > analysis['total_transactions'] * 0.3:
                print(f"      • 💰 HIGH VALUE PATTERN: {patterns['high_amount']} unusually large transactions")
            
            if analysis['avg_quantum_score'] > 0.8:
                print(f"      • ⚛️ QUANTUM CERTAINTY: {analysis['avg_quantum_score']*100:.1f}% quantum fraud probability")
        
        # Show sample transaction IDs
        if analysis['fraud_transaction_ids']:
            print(f"   📋 SAMPLE FRAUD TRANSACTION IDs:")
            sample_ids = analysis['fraud_transaction_ids'][:5]
            for tx_id in sample_ids:
                print(f"      • {tx_id}")
            if len(analysis['fraud_transaction_ids']) > 5:
                print(f"      • ... and {len(analysis['fraud_transaction_ids']) - 5} more")
    
    # Show top fraudsters from comprehensive analysis
    print(f"\n🏆 TOP 5 FRAUDSTERS (BY QUANTUM ANALYSIS):")
    print("-" * 80)
    
    for i, fraudster in enumerate(comprehensive['top_fraudsters'], 1):
        print(f"\n{i}. {fraudster['user_name']}")
        print(f"   🎯 Quantum Risk Score: {fraudster['risk_score']*100:.1f}%")
        print(f"   📊 Transaction Count: {fraudster['total_transactions']} total, {fraudster['fraud_transactions']} fraud")
        print(f"   💰 Total Amount: ₹{fraudster['total_amount']:,.0f}")
        print(f"   ⚛️ Quantum Score: {fraudster['avg_quantum_score']*100:.1f}%")
        
        if fraudster['fraud_explanation']:
            print(f"   🚨 QUANTUM FRAUD BASIS:")
            for explanation in fraudster['fraud_explanation'][:3]:  # Show first 3 explanations
                print(f"      • {explanation}")
    
    print(f"\n✅ DETAILED ANALYSIS COMPLETE!")
    print(f"📈 Analysis based on {len(transactions)} transactions")
    print(f"🎯 Top fraudster has {sorted_users[0][1]['fraud_transactions']} fraud transactions")
    print(f"⚛️ Quantum algorithm identified {len(comprehensive['top_fraudsters'])} high-risk users")

if __name__ == "__main__":
    detailed_fraud_transaction_analysis()
