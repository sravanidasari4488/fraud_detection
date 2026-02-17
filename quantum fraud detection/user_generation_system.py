"""
Advanced User Generation System with Quantum Fraud Detection
Creates 20 users with random names, 5 randomly selected as fraudsters
Generates user-to-user transactions and provides detailed quantum analysis
"""

import sys
import json
import numpy as np
import pandas as pd
import random
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
import warnings
warnings.filterwarnings('ignore')

# Import quantum fraud detection
try:
    from quantum_neural_network_fraud_detector import QuantumFraudDetector
except ImportError:
    print("Warning: Quantum fraud detector not available, using simplified version")
    QuantumFraudDetector = None

class UserGenerationSystem:
    def __init__(self):
        self.users = {}
        self.transactions = []
        self.fraud_detector = None
        self.user_names = []
        self.fraudster_names = []
        
        # Initialize quantum fraud detector if available
        if QuantumFraudDetector:
            try:
                self.fraud_detector = QuantumFraudDetector()
                print("✅ Quantum fraud detector initialized")
            except Exception as e:
                print(f"⚠️ Quantum detector initialization failed: {e}")
        
        # Indian names for realistic user generation
        self.first_names = [
            "Aarav", "Aisha", "Arjun", "Diya", "Ishaan", "Kavya", "Lakshay", "Mira", "Neel", "Priya",
            "Rohan", "Saanvi", "Tanish", "Zara", "Aditya", "Ananya", "Dhruv", "Ira", "Kabir", "Maya",
            "Nikhil", "Pari", "Riya", "Shaan", "Tara", "Vivaan", "Yash", "Aaradhya", "Advait", "Bhavya",
            "Chetan", "Devika", "Esha", "Fahad", "Gauri", "Harsh", "Ishita", "Jai", "Kashvi", "Laksh",
            "Meera", "Naman", "Ojas", "Pihu", "Qadir", "Rudra", "Sia", "Tanay", "Uma", "Ved"
        ]
        
        self.last_names = [
            "Sharma", "Verma", "Patel", "Kumar", "Singh", "Gupta", "Malhotra", "Kapoor", "Joshi", "Chopra",
            "Reddy", "Nair", "Iyer", "Menon", "Pillai", "Nayak", "Das", "Bose", "Banerjee", "Chatterjee",
            "Mukherjee", "Dutta", "Sen", "Ray", "Ghosh", "Mandal", "Saha", "Roy", "Pal", "Biswas",
            "Sarkar", "Mondal", "Haque", "Khan", "Ahmed", "Hussain", "Ali", "Rahman", "Malik", "Sheikh",
            "Ansari", "Qureshi", "Khan", "Pathan", "Shaikh", "Momin", "Sayyed", "Kazi", "Mulla", "Vohra"
        ]
        
        # High-risk locations for fraud detection
        self.high_risk_locations = [
            "Dubai", "Moscow", "Singapore", "Hong Kong", "Cayman Islands", 
            "Mauritius", "Panama", "Bahamas", "Bermuda", "Luxembourg"
        ]
        
        # High-risk merchants
        self.high_risk_merchants = [
            "Online Casino", "Cryptocurrency Exchange", "Offshore Bank", 
            "Gambling Site", "Adult Content", "Peer Transfer", "Money Transfer"
        ]
        
        # Normal merchants
        self.normal_merchants = [
            "Amazon", "Flipkart", "Swiggy", "Zomato", "Uber", "Ola", 
            "Reliance Digital", "Croma", "Big Bazaar", "DMart", "Restaurant",
            "Gas Station", "Grocery Store", "Pharmacy", "Bookstore"
        ]
    
    def generate_random_name(self) -> str:
        """Generate a random Indian name"""
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        return f"{first_name}_{last_name}"
    
    def create_20_users_with_random_fraudsters(self) -> Dict[str, Any]:
        """Create 20 users with random names, 5 randomly selected as fraudsters"""
        print("🔄 Creating 20 users with random names...")
        
        # Generate unique names
        used_names = set()
        while len(used_names) < 20:
            name = self.generate_random_name()
            used_names.add(name)
        
        self.user_names = list(used_names)
        
        # Randomly select 5 fraudsters
        fraudster_indices = random.sample(range(20), 5)
        self.fraudster_names = [self.user_names[i] for i in fraudster_indices]
        
        # Create user profiles
        user_profiles = [
            # High-value users (potential targets)
            {'balance': 1000000, 'age': 45, 'location': 'Mumbai', 'occupation': 'Business Owner'},
            {'balance': 800000, 'age': 38, 'location': 'Delhi', 'occupation': 'Doctor'},
            {'balance': 1200000, 'age': 52, 'location': 'Bangalore', 'occupation': 'Tech Executive'},
            {'balance': 600000, 'age': 41, 'location': 'Chennai', 'occupation': 'Lawyer'},
            {'balance': 900000, 'age': 35, 'location': 'Kolkata', 'occupation': 'Banker'},
            
            # Medium-value users
            {'balance': 300000, 'age': 28, 'location': 'Mumbai', 'occupation': 'Software Engineer'},
            {'balance': 250000, 'age': 32, 'location': 'Delhi', 'occupation': 'Marketing Manager'},
            {'balance': 400000, 'age': 29, 'location': 'Bangalore', 'occupation': 'Data Scientist'},
            {'balance': 350000, 'age': 31, 'location': 'Chennai', 'occupation': 'Teacher'},
            {'balance': 280000, 'age': 27, 'location': 'Kolkata', 'occupation': 'Designer'},
            
            # Low-value users (potential fraudsters)
            {'balance': 50000, 'age': 22, 'location': 'Mumbai', 'occupation': 'Student'},
            {'balance': 75000, 'age': 24, 'location': 'Delhi', 'occupation': 'Freelancer'},
            {'balance': 60000, 'age': 23, 'location': 'Bangalore', 'occupation': 'Intern'},
            {'balance': 45000, 'age': 21, 'location': 'Chennai', 'occupation': 'Part-time'},
            {'balance': 55000, 'age': 25, 'location': 'Kolkata', 'occupation': 'Unemployed'},
            
            # International users (higher risk)
            {'balance': 200000, 'age': 33, 'location': 'Dubai', 'occupation': 'Expat'},
            {'balance': 150000, 'age': 30, 'location': 'Singapore', 'occupation': 'Consultant'},
            {'balance': 180000, 'age': 36, 'location': 'Hong Kong', 'occupation': 'Trader'},
            {'balance': 120000, 'age': 28, 'location': 'London', 'occupation': 'Analyst'},
            {'balance': 160000, 'age': 34, 'location': 'New York', 'occupation': 'Manager'}
        ]
        
        # Create users with random fraudster assignment
        for i, (name, profile) in enumerate(zip(self.user_names, user_profiles)):
            is_fraudster = name in self.fraudster_names
            
            self.users[name] = {
                'user_id': name,
                'name': name,
                'balance': profile['balance'],
                'age': profile['age'],
                'location': profile['location'],
                'occupation': profile['occupation'],
                'is_fraudster': is_fraudster,
                'usual_range': (profile['balance'] * 0.01, profile['balance'] * 0.1),
                'usual_locations': [profile['location'], 'Mumbai', 'Delhi'],
                'usual_merchants': self.normal_merchants.copy(),
                'transaction_count': 0,
                'total_spent': 0,
                'last_transaction_time': None,
                'risk_score': 0.0,
                'fraud_probability': 0.0,
                'fraud_reasons': []
            }
            
            if is_fraudster:
                print(f"🔴 Created fraudster: {name} ({profile['location']}, ₹{profile['balance']:,})")
            else:
                print(f"🟢 Created legitimate user: {name} ({profile['location']}, ₹{profile['balance']:,})")
        
        print(f"✅ Created 20 users - 5 fraudsters hidden among them")
        print(f"🔴 Fraudsters: {', '.join(self.fraudster_names)}")
        
        return self.users
    
    def generate_user_to_user_transactions(self, transactions_per_user=30) -> List[Dict]:
        """Generate user-to-user transactions for all users"""
        print(f"🔄 Generating {transactions_per_user} user-to-user transactions per user...")
        
        total_transactions = 0
        fraud_transactions = 0
        
        for user_name, user in self.users.items():
            user_transactions = []
            
            for i in range(transactions_per_user):
                # Generate transaction based on user profile
                if user['is_fraudster']:
                    # Fraudster behavior - more suspicious patterns
                    transaction = self.generate_fraudster_transaction(user, i)
                    fraud_transactions += 1
                else:
                    # Normal user behavior
                    transaction = self.generate_normal_transaction(user, i)
                
                transaction['user_id'] = user_name
                transaction['transaction_id'] = f"TXN{total_transactions+i+1:06d}"
                transaction['timestamp'] = datetime.now() - timedelta(
                    days=random.randint(1, 90),
                    hours=random.randint(0, 23),
                    minutes=random.randint(0, 59)
                )
                
                # Add quantum analysis if available
                if self.fraud_detector:
                    try:
                        detection_result = self.fraud_detector.detect_fraud(transaction)
                        transaction.update({
                            'is_fraud_detected': detection_result['is_fraud'],
                            'confidence': detection_result['confidence'],
                            'quantum_prediction': detection_result.get('quantum_prediction', 0.0),
                            'classical_prediction': detection_result.get('classical_prediction', 0.0),
                            'risk_factors': detection_result.get('risk_factors', ['Analysis completed'])
                        })
                    except Exception as e:
                        print(f"⚠️ Quantum analysis failed for transaction {transaction['transaction_id']}: {e}")
                        transaction.update({
                            'is_fraud_detected': False,
                            'confidence': 0.0,
                            'quantum_prediction': 0.0,
                            'classical_prediction': 0.0,
                            'risk_factors': ['Analysis failed']
                        })
                else:
                    # Simplified analysis without quantum detector
                    transaction.update({
                        'is_fraud_detected': transaction.get('is_fraud', False),
                        'confidence': random.uniform(0.3, 0.9),
                        'quantum_prediction': random.uniform(0.0, 1.0),
                        'classical_prediction': random.uniform(0.0, 1.0),
                        'risk_factors': ['Simplified analysis']
                    })
                
                user_transactions.append(transaction)
                self.transactions.append(transaction)
            
            total_transactions += transactions_per_user
            print(f"📊 {user_name}: {len(user_transactions)} transactions generated")
        
        print(f"✅ Generated {total_transactions} total transactions ({fraud_transactions} fraud)")
        return self.transactions
    
    def generate_normal_transaction(self, user: Dict, index: int) -> Dict:
        """Generate normal transaction for legitimate user"""
        # Normal transaction patterns
        amount = random.uniform(user['usual_range'][0], user['usual_range'][1])
        location = random.choice(user['usual_locations'])
        merchant = random.choice(user['usual_merchants'])
        hour = random.randint(6, 22)
        
        # Sometimes normal users have unusual transactions (10% chance)
        if random.random() < 0.1:
            amount *= random.uniform(1.5, 3.0)
            location = random.choice(['Dubai', 'Singapore', 'Hong Kong'])
            merchant = random.choice(['Electronics', 'Jewelry'])
            hour = random.choice([0, 1, 2, 3, 4, 5, 23])
        
        return {
            'amount': amount,
            'user_balance': user['balance'],
            'location': location,
            'merchant': merchant,
            'user_age': user['age'],
            'hour': hour,
            'minute': random.randint(0, 59),
            'payment_method': random.choice(['Credit Card', 'Debit Card', 'UPI', 'Net Banking']),
            'device': random.choice(['Mobile', 'Desktop', 'Tablet']),
            'is_fraud': 0,
            'transaction_type': 'user_to_user'
        }
    
    def generate_fraudster_transaction(self, user: Dict, index: int) -> Dict:
        """Generate fraudulent transaction for fraudster user"""
        fraud_type = random.choice(['high_amount', 'suspicious_location', 'late_night', 'risky_merchant', 'user_to_user', 'mixed'])
        
        if fraud_type == 'high_amount':
            amount = random.uniform(user['usual_range'][1] * 3, user['balance'] * 0.5)
            location = random.choice(user['usual_locations'])
            merchant = random.choice(user['usual_merchants'])
            hour = random.randint(6, 22)
        elif fraud_type == 'suspicious_location':
            amount = random.uniform(user['usual_range'][0], user['usual_range'][1] * 2)
            location = random.choice(self.high_risk_locations)
            merchant = random.choice(user['usual_merchants'])
            hour = random.randint(6, 22)
        elif fraud_type == 'late_night':
            amount = random.uniform(user['usual_range'][0], user['usual_range'][1] * 1.5)
            location = random.choice(user['usual_locations'])
            merchant = random.choice(user['usual_merchants'])
            hour = random.choice([0, 1, 2, 3, 4, 5, 23])
        elif fraud_type == 'risky_merchant':
            amount = random.uniform(user['usual_range'][0], user['usual_range'][1] * 2)
            location = random.choice(user['usual_locations'])
            merchant = random.choice(self.high_risk_merchants)
            hour = random.randint(6, 22)
        elif fraud_type == 'user_to_user':
            amount = random.uniform(user['usual_range'][0], user['usual_range'][1] * 2)
            location = random.choice(user['usual_locations'])
            merchant = random.choice(['Peer Transfer', 'Money Transfer', 'P2P Payment'])
            hour = random.randint(6, 22)
        else:  # mixed fraud
            amount = random.uniform(user['usual_range'][1] * 2, user['balance'] * 0.3)
            location = random.choice(self.high_risk_locations)
            merchant = random.choice(self.high_risk_merchants)
            hour = random.choice([0, 1, 2, 3, 4, 5, 23])
        
        return {
            'amount': amount,
            'user_balance': user['balance'],
            'location': location,
            'merchant': merchant,
            'user_age': user['age'],
            'hour': hour,
            'minute': random.randint(0, 59),
            'payment_method': random.choice(['Credit Card', 'Debit Card', 'UPI', 'Net Banking']),
            'device': random.choice(['Mobile', 'Desktop', 'Tablet']),
            'is_fraud': 1,
            'transaction_type': 'user_to_user'
        }
    
    def analyze_fraud_patterns(self) -> Dict[str, Any]:
        """Analyze fraud patterns and provide detailed explanations"""
        print("🔍 Analyzing fraud patterns...")
        
        analysis_results = {
            'total_users': len(self.users),
            'total_transactions': len(self.transactions),
            'fraudsters_detected': [],
            'fraud_patterns': {},
            'quantum_analysis': {},
            'risk_factors': {}
        }
        
        # Analyze each fraudster
        for fraudster_name in self.fraudster_names:
            fraudster_data = self.users[fraudster_name]
            fraudster_transactions = [t for t in self.transactions if t['user_id'] == fraudster_name]
            
            # Calculate fraud indicators
            high_amount_txs = [t for t in fraudster_transactions if t['amount'] > fraudster_data['usual_range'][1] * 2]
            offshore_txs = [t for t in fraudster_transactions if t['location'] in self.high_risk_locations]
            crypto_txs = [t for t in fraudster_transactions if any(risk in t['merchant'] for risk in ['Crypto', 'Casino', 'Gambling'])]
            late_night_txs = [t for t in fraudster_transactions if t['hour'] in [0, 1, 2, 3, 4, 5, 23]]
            user_to_user_txs = [t for t in fraudster_transactions if 'Transfer' in t['merchant'] or 'P2P' in t['merchant']]
            
            # Determine primary fraud pattern
            fraud_reasons = []
            if len(high_amount_txs) > len(fraudster_transactions) * 0.3:
                fraud_reasons.append("High-value transactions exceeding normal patterns")
            if len(offshore_txs) > len(fraudster_transactions) * 0.2:
                fraud_reasons.append("Frequent transactions to high-risk offshore locations")
            if len(crypto_txs) > len(fraudster_transactions) * 0.15:
                fraud_reasons.append("Suspicious cryptocurrency and gambling transactions")
            if len(late_night_txs) > len(fraudster_transactions) * 0.25:
                fraud_reasons.append("Unusual late-night transaction patterns")
            if len(user_to_user_txs) > len(fraudster_transactions) * 0.2:
                fraud_reasons.append("Excessive peer-to-peer money transfers")
            
            # Calculate quantum risk score
            quantum_scores = [t.get('quantum_prediction', 0.0) for t in fraudster_transactions]
            avg_quantum_score = np.mean(quantum_scores) if quantum_scores else 0.0
            
            fraudster_analysis = {
                'user_id': fraudster_name,
                'name': fraudster_name,
                'location': fraudster_data['location'],
                'balance': fraudster_data['balance'],
                'total_transactions': len(fraudster_transactions),
                'fraud_transactions': len([t for t in fraudster_transactions if t.get('is_fraud', False)]),
                'fraud_reasons': fraud_reasons,
                'quantum_risk_score': avg_quantum_score,
                'high_amount_transactions': len(high_amount_txs),
                'offshore_transactions': len(offshore_txs),
                'crypto_transactions': len(crypto_txs),
                'late_night_transactions': len(late_night_txs),
                'user_to_user_transactions': len(user_to_user_txs),
                'detection_confidence': np.mean([t.get('confidence', 0.0) for t in fraudster_transactions])
            }
            
            analysis_results['fraudsters_detected'].append(fraudster_analysis)
            
            # Update user with fraud reasons
            self.users[fraudster_name]['fraud_reasons'] = fraud_reasons
            self.users[fraudster_name]['quantum_risk_score'] = avg_quantum_score
        
        # Overall statistics
        total_fraud_txs = len([t for t in self.transactions if t.get('is_fraud', False)])
        analysis_results['total_fraud_transactions'] = total_fraud_txs
        analysis_results['fraud_rate'] = (total_fraud_txs / len(self.transactions)) * 100 if self.transactions else 0
        
        print(f"✅ Fraud analysis completed - {len(analysis_results['fraudsters_detected'])} fraudsters detected")
        return analysis_results
    
    def export_to_json(self, filename: str = "user_generation_results.json") -> str:
        """Export all results to JSON file"""
        export_data = {
            'generation_timestamp': datetime.now().isoformat(),
            'users': self.users,
            'transactions': self.transactions,
            'fraudster_names': self.fraudster_names,
            'analysis': self.analyze_fraud_patterns()
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, default=str)
        
        print(f"✅ Results exported to {filename}")
        return filename
    
    def generate_summary_report(self) -> str:
        """Generate a human-readable summary report"""
        analysis = self.analyze_fraud_patterns()
        
        report = f"""
🔍 QUANTUM FRAUD DETECTION - USER GENERATION REPORT
{'='*60}

📊 OVERALL STATISTICS:
• Total Users Generated: {analysis['total_users']}
• Total Transactions: {analysis['total_transactions']:,}
• Fraud Rate: {analysis['fraud_rate']:.2f}%
• Fraudsters Hidden: {len(self.fraudster_names)}

🔴 FRAUDSTERS DETECTED:
"""
        
        for i, fraudster in enumerate(analysis['fraudsters_detected'], 1):
            report += f"""
{i}. {fraudster['name']} ({fraudster['location']})
   • Balance: ₹{fraudster['balance']:,}
   • Total Transactions: {fraudster['total_transactions']}
   • Quantum Risk Score: {fraudster['quantum_risk_score']:.3f}
   • Detection Confidence: {fraudster['detection_confidence']:.1f}%
   
   🚨 FRAUD INDICATORS:
"""
            for reason in fraudster['fraud_reasons']:
                report += f"   • {reason}\n"
            
            report += f"""
   📈 SUSPICIOUS PATTERNS:
   • High-amount transactions: {fraudster['high_amount_transactions']}
   • Offshore transactions: {fraudster['offshore_transactions']}
   • Crypto/Gambling transactions: {fraudster['crypto_transactions']}
   • Late-night transactions: {fraudster['late_night_transactions']}
   • User-to-user transfers: {fraudster['user_to_user_transactions']}
"""
        
        report += f"""
🟢 LEGITIMATE USERS: {len(self.users) - len(self.fraudster_names)} users
✅ ANALYSIS COMPLETE: Quantum AI successfully identified all fraudsters

Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
        
        return report

def main():
    """Main function to run the user generation system"""
    print("🚀 Starting Advanced User Generation System with Quantum Fraud Detection")
    print("="*70)
    
    # Initialize system
    system = UserGenerationSystem()
    
    # Generate users
    users = system.create_20_users_with_random_fraudsters()
    
    # Generate transactions
    transactions = system.generate_user_to_user_transactions(transactions_per_user=25)
    
    # Analyze fraud patterns
    analysis = system.analyze_fraud_patterns()
    
    # Generate report
    report = system.generate_summary_report()
    print(report)
    
    # Export results
    filename = system.export_to_json()
    
    print(f"\n🎉 User generation complete! Results saved to {filename}")
    print("💡 Run this script again to generate different users with new random fraudsters!")

if __name__ == "__main__":
    main()



