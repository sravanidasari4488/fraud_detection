#!/usr/bin/env python3
"""
Test Balanced Quantum Analysis Logic
Shows how the new balanced quantum scoring works
"""

def test_balanced_quantum_analysis():
    print("🧠 BALANCED QUANTUM ANALYSIS TEST")
    print("=" * 50)
    
    # Test cases with different scenarios
    test_cases = [
        {
            "name": "Normal Transaction",
            "amount": 1000,
            "location": "Mumbai",
            "merchant": "Grocery Store",
            "hour": 14,
            "user_age": 35,
            "index": 1
        },
        {
            "name": "High Amount Transaction",
            "amount": 75000,
            "location": "Mumbai",
            "merchant": "Bank Transfer",
            "hour": 14,
            "user_age": 35,
            "index": 2
        },
        {
            "name": "Offshore Transaction",
            "amount": 25000,
            "location": "Dubai",
            "merchant": "Bank Transfer",
            "hour": 14,
            "user_age": 35,
            "index": 3
        },
        {
            "name": "Crypto Transaction",
            "amount": 15000,
            "location": "Mumbai",
            "merchant": "Crypto Exchange",
            "hour": 14,
            "user_age": 35,
            "index": 4
        },
        {
            "name": "Late Night Transaction",
            "amount": 5000,
            "location": "Mumbai",
            "merchant": "Online Casino",
            "hour": 2,
            "user_age": 35,
            "index": 5
        },
        {
            "name": "Zero Amount Peer Transfer",
            "amount": 0,
            "location": "Mumbai",
            "merchant": "Peer Transfer",
            "hour": 14,
            "user_age": 35,
            "index": 6
        },
        {
            "name": "Normal Zero Amount",
            "amount": 0,
            "location": "Mumbai",
            "merchant": "Grocery Store",
            "hour": 14,
            "user_age": 35,
            "index": 7
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n{i}. {case['name']}")
        print(f"   Amount: ₹{case['amount']:,}")
        print(f"   Location: {case['location']}")
        print(f"   Merchant: {case['merchant']}")
        print(f"   Hour: {case['hour']}")
        print(f"   User Age: {case['user_age']}")
        
        # Calculate quantum score
        quantum_score = calculate_balanced_quantum_score(case)
        fraud_status = get_fraud_status(quantum_score)
        
        print(f"   Quantum Score: {quantum_score:.3f} ({quantum_score*100:.1f}%)")
        print(f"   Status: {fraud_status}")
        print("-" * 40)

def calculate_balanced_quantum_score(transaction):
    """Calculate balanced quantum score"""
    quantum_score = 0.1  # Normal base score
    
    # Amount-based scoring (realistic)
    amount = transaction['amount']
    if amount > 50000:
        quantum_score += 0.3
    elif amount > 10000:
        quantum_score += 0.15
    if amount > 100000:
        quantum_score += 0.1
    if amount > 50000:
        quantum_score += 0.05
    
    # Location-based scoring (realistic)
    location = transaction['location']
    high_risk_locations = ['Dubai', 'Moscow', 'Singapore', 'Hong Kong', 'Cayman Islands', 'Panama', 'Mauritius']
    if location in high_risk_locations:
        quantum_score += 0.25
    
    # Merchant-based scoring (realistic)
    merchant = transaction['merchant']
    high_risk_merchants = ['Crypto Exchange', 'Online Casino', 'Gambling Site', 'Offshore Bank', 'Mixer Service']
    if merchant in high_risk_merchants:
        quantum_score += 0.25
    
    # Time-based scoring (realistic)
    hour = transaction['hour']
    if 0 <= hour <= 5:
        quantum_score += 0.2
    if hour >= 22 or hour <= 6:
        quantum_score += 0.1
    
    # Age-based scoring (realistic)
    user_age = transaction['user_age']
    if user_age < 25 or user_age > 65:
        quantum_score += 0.05
    if user_age < 20 or user_age > 70:
        quantum_score += 0.1
    
    # Smart pattern detection (only for suspicious patterns)
    index = transaction['index']
    if index % 50 == 0:
        quantum_score += 0.05
    if amount == 0 and merchant == 'Peer Transfer':
        quantum_score += 0.1
    
    # Small quantum fluctuations (realistic)
    import random
    quantum_score += (random.random() - 0.5) * 0.05
    
    return min(quantum_score, 0.95)

def get_fraud_status(quantum_score):
    """Get fraud status based on quantum score"""
    if quantum_score >= 0.8:
        return "FRAUD"
    elif quantum_score >= 0.6:
        return "HIGH_RISK"
    elif quantum_score >= 0.4:
        return "SUSPICIOUS"
    elif quantum_score >= 0.2:
        return "LOW_RISK"
    else:
        return "NORMAL"

if __name__ == "__main__":
    test_balanced_quantum_analysis()
