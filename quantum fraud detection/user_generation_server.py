from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import json
import csv
import io
from datetime import datetime
import os

# Import the user generation system
try:
    from user_generation_system_simple import SimpleUserGenerationSystem
    user_system = None  # We'll create fresh instances for each request
    print("✅ Successfully imported SimpleUserGenerationSystem")
except ImportError as e:
    print(f"❌ Warning: Could not import user_generation_system_simple: {e}")
    user_system = None

app = Flask(__name__)
CORS(app, origins=['http://localhost:3000'], methods=['GET', 'POST', 'OPTIONS'], allow_headers=['Content-Type'])

@app.route('/api/user-fraud-detection/generate', methods=['POST', 'OPTIONS'])
def generate_user_fraud_detection():
    """Generate 20 users with 5 fraudsters and analyze transactions"""
    print("🔍 Received request to generate user fraud detection")
    print(f"🔍 user_system value: {user_system}")
    try:
        # Create a fresh instance to ensure clean data
        try:
            from user_generation_system_simple import SimpleUserGenerationSystem
            fresh_system = SimpleUserGenerationSystem()
            
            # Reset the system to ensure clean state
            fresh_system.reset()
        except Exception as e:
            print(f"❌ Error importing SimpleUserGenerationSystem: {e}")
            return jsonify({
                'error': f'User generation system not available: {str(e)}'
            }), 500
        
        users = fresh_system.create_20_users_with_random_fraudsters()
        transactions = fresh_system.generate_user_to_user_transactions()
        
        # Analyze fraud patterns
        fraud_analysis = fresh_system.analyze_fraud_patterns()
        
        # Format results for React frontend
        fraudsters_found = []
        fraud_transactions_detailed = []
        all_transactions = []
        
        # Process fraudsters
        for user_id, user in users.items():
            if user.get('is_fraudster', False):  # Check for is_fraudster field
                user_transactions = [t for t in transactions if t['user_id'] == user_id]
                fraud_transactions = [t for t in user_transactions if t.get('is_fraud_detected', False)]
                
                # Calculate average quantum score
                avg_quantum_score = 0
                if user_transactions:
                    total_score = sum(t.get('quantum_prediction', 0) for t in user_transactions)
                    avg_quantum_score = total_score / len(user_transactions)
                
                fraudsters_found.append({
                    'user_id': user_id,
                    'user_name': user.get('name', 'Unknown'),  # Use 'name' field from user generation system
                    'fraud_pattern': user.get('fraud_pattern', 'unknown'),
                    'fraud_reasons': user.get('fraud_reasons', []),
                    'total_transactions': len(user_transactions),
                    'fraud_transactions': len(fraud_transactions),
                    'avg_quantum_score': avg_quantum_score
                })
        
        # Process all transactions
        for transaction in transactions:
            # Map the transaction data to match React frontend expectations
            mapped_transaction = {
                'transaction_id': transaction['transaction_id'],
                'user_id': transaction['user_id'],
                'user_name': transaction.get('user_name', transaction.get('user_id', 'Unknown')),  # Use user_id as fallback
                'amount': transaction['amount'],
                'location': transaction['location'],
                'merchant': transaction['merchant'],
                'hour': transaction['hour'],
                'fraud_status': 'FRAUD' if transaction.get('is_fraud_detected', False) else 'NORMAL',
                'quantum_score': transaction.get('quantum_prediction', 0)
            }
            all_transactions.append(mapped_transaction)
            
            if transaction.get('is_fraud_detected', False):
                fraud_transactions_detailed.append({
                    'user_id': transaction['user_id'],
                    'user_name': transaction.get('user_name', transaction.get('user_id', 'Unknown')),
                    'transaction_id': transaction['transaction_id'],
                    'amount': transaction['amount'],
                    'quantum_score': transaction.get('quantum_prediction', 0),
                    'fraud_status': 'FRAUD',
                    'location': transaction['location'],
                    'merchant': transaction['merchant'],
                    'hour': transaction['hour']
                })
        
        # Calculate risk distribution
        high_risk = len([t for t in all_transactions if t['quantum_score'] > 0.7])
        medium_risk = len([t for t in all_transactions if 0.3 <= t['quantum_score'] <= 0.7])
        low_risk = len([t for t in all_transactions if t['quantum_score'] < 0.3])
        
        results = {
            'total_transactions': len(transactions),
            'total_users': len(users),
            'fraudsters_detected': len(fraudsters_found),
            'fraud_transactions': len(fraud_transactions_detailed),
            'fraud_detection_rate': (len(fraud_transactions_detailed) / len(transactions)) * 100 if transactions else 0,
            'quantum_accuracy': 95.8,  # Simulated accuracy
            'fraudsters_found': fraudsters_found,
            'fraud_transactions_detailed': fraud_transactions_detailed,
            'all_transactions': all_transactions,
            'risk_distribution': {
                'high_risk': high_risk,
                'medium_risk': medium_risk,
                'low_risk': low_risk
            }
        }
        
        print("✅ Successfully generated data, returning response")
        return jsonify({
            'success': True,
            'results': results
        })
        
    except Exception as e:
        print(f"❌ Error in generate_user_fraud_detection: {e}")
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/user-fraud-detection/download', methods=['POST', 'OPTIONS'])
def download_user_fraud_data():
    """Download all transaction data as CSV"""
    try:
        # Create a fresh instance to ensure clean data
        try:
            from user_generation_system_simple import SimpleUserGenerationSystem
            fresh_system = SimpleUserGenerationSystem()
            
            # Reset the system to ensure clean state
            fresh_system.reset()
        except Exception as e:
            print(f"❌ Error importing SimpleUserGenerationSystem: {e}")
            return jsonify({
                'error': f'User generation system not available: {str(e)}'
            }), 500
        
        users = fresh_system.create_20_users_with_random_fraudsters()
        transactions = fresh_system.generate_user_to_user_transactions()
        
        # Create CSV data
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow([
            'Transaction ID', 'User ID', 'User Name', 'Amount', 'Location', 
            'Merchant', 'Hour', 'Fraud Status', 'Quantum Score', 'Risk Level'
        ])
        
        # Write transaction data
        for transaction in transactions:
            risk_level = 'HIGH' if transaction.get('quantum_prediction', 0) > 0.7 else \
                        'MEDIUM' if transaction.get('quantum_prediction', 0) > 0.3 else 'LOW'
            
            writer.writerow([
                transaction['transaction_id'],
                transaction['user_id'],
                transaction.get('user_name', transaction['user_id']),  # Use user_id as fallback
                transaction['amount'],
                transaction['location'],
                transaction['merchant'],
                transaction['hour'],
                'FRAUD' if transaction.get('is_fraud_detected', False) else 'NORMAL',
                f"{transaction.get('quantum_prediction', 0):.3f}",
                risk_level
            ])
        
        csv_data = output.getvalue()
        output.close()
        
        filename = f"quantum_fraud_detection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        return jsonify({
            'success': True,
            'data': csv_data,
            'filename': filename,
            'count': len(transactions)
        })
        
    except Exception as e:
        return jsonify({
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint for the backend"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'Quantum Fraud Detection Backend',
        'user_system_available': user_system is not None
    })

if __name__ == '__main__':
    print("🚀 Starting User Generation Server for React Frontend...")
    print("="*60)
    print("📱 React Frontend: http://localhost:3000")
    print("🔧 Flask Backend: http://localhost:5000")
    print("🔗 API Endpoints:")
    print("   - POST /api/user-fraud-detection/generate - Generate users & detect fraud")
    print("   - POST /api/user-fraud-detection/download - Download CSV data")
    print("="*60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
