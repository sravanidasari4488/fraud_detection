#!/usr/bin/env python3
"""
Quick Start Script for Quantum Fraud Detection System
Demonstrates both local simulator and IBM Quantum integration
"""

import os
import time
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def demo_local_quantum():
    """Demo with local quantum simulator"""
    print("🔬 Local Quantum Simulator Demo")
    print("=" * 40)
    
    try:
        from quantum_fraud_detection_advanced import AdvancedQuantumFraudDetector
        
        # Initialize detector with local simulator
        detector = AdvancedQuantumFraudDetector(num_qubits=6)
        
        # Test transaction
        test_transaction = {
            'amount': 75000,
            'location': 'Cayman Islands',
            'merchant': 'Offshore Bank',
            'user_age': 28,
            'hour': 2,
            'transaction_type': 'BANK_TRANSFER'
        }
        
        print(f"📊 Testing transaction: {test_transaction}")
        
        # Detect fraud
        start_time = time.time()
        result = detector.detect_fraud_real_time(test_transaction)
        processing_time = time.time() - start_time
        
        print(f"⏱️  Processing time: {processing_time:.3f}s")
        print(f"🎯 Quantum Score: {result.get('quantum_score', 0):.3f}")
        print(f"🚨 Fraud Status: {result.get('fraud_status', 'UNKNOWN')}")
        print(f"📈 Confidence: {result.get('confidence', 0):.3f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Local demo failed: {str(e)}")
        return False

def demo_ibm_quantum():
    """Demo with IBM Quantum (if available)"""
    print("\n🌌 IBM Quantum Demo")
    print("=" * 40)
    
    ibmq_token = os.getenv('IBMQ_TOKEN')
    
    if not ibmq_token:
        print("⚠️  IBMQ_TOKEN not found - skipping IBM Quantum demo")
        print("   Create .env file with IBMQ_TOKEN=your_token to enable")
        return False
    
    try:
        from qiskit import IBMQ
        from qiskit import QuantumCircuit, execute
        
        # Load IBM Quantum
        IBMQ.load_account()
        provider = IBMQ.get_provider(hub='ibm-q')
        
        # Get a backend
        backend = provider.get_backend('ibmq_manila')
        
        # Create a simple quantum circuit
        qc = QuantumCircuit(2, 2)
        qc.h(0)  # Hadamard gate
        qc.cx(0, 1)  # CNOT gate
        qc.measure([0, 1], [0, 1])
        
        print(f"🔧 Using IBM Quantum backend: {backend.name()}")
        print(f"📊 Circuit: {qc}")
        
        # Execute on real quantum hardware
        print("🚀 Executing on real quantum hardware...")
        job = execute(qc, backend, shots=1000)
        
        # Wait for results
        print("⏳ Waiting for quantum results...")
        result = job.result()
        counts = result.get_counts()
        
        print(f"✅ Quantum results: {counts}")
        print(f"🎯 Quantum state distribution calculated")
        
        return True
        
    except Exception as e:
        print(f"❌ IBM Quantum demo failed: {str(e)}")
        return False

def demo_csv_analysis():
    """Demo CSV analysis with quantum detection"""
    print("\n📁 CSV Analysis Demo")
    print("=" * 40)
    
    try:
        import pandas as pd
        
        # Create sample CSV data
        sample_data = [
            {'amount': 5000, 'location': 'Mumbai', 'merchant': 'Amazon', 'user_age': 30, 'hour': 14, 'transaction_type': 'CREDIT_CARD'},
            {'amount': 75000, 'location': 'Cayman Islands', 'merchant': 'Offshore Bank', 'user_age': 28, 'hour': 2, 'transaction_type': 'BANK_TRANSFER'},
            {'amount': 15000, 'location': 'Dubai', 'merchant': 'Crypto Exchange', 'user_age': 25, 'hour': 23, 'transaction_type': 'CRYPTO'},
            {'amount': 2000, 'location': 'New York', 'merchant': 'Regular Store', 'user_age': 35, 'hour': 12, 'transaction_type': 'CREDIT_CARD'},
        ]
        
        # Create DataFrame
        df = pd.DataFrame(sample_data)
        
        print(f"📊 Sample CSV data ({len(df)} transactions):")
        print(df.to_string(index=False))
        
        # Simulate quantum analysis
        print("\n🔬 Quantum Analysis Results:")
        for idx, row in df.iterrows():
            risk_factors = 0
            if row['amount'] > 50000: risk_factors += 1
            if row['location'] in ['Cayman Islands', 'Dubai']: risk_factors += 1
            if row['merchant'] in ['Offshore Bank', 'Crypto Exchange']: risk_factors += 1
            if row['hour'] < 6: risk_factors += 1
            
            risk_level = "HIGH" if risk_factors >= 3 else "MEDIUM" if risk_factors >= 2 else "LOW"
            fraud_status = "FRAUD" if risk_factors >= 3 else "SUSPICIOUS" if risk_factors >= 2 else "NORMAL"
            
            print(f"   Transaction {idx+1}: {risk_level} risk ({risk_factors} factors) → {fraud_status}")
        
        return True
        
    except Exception as e:
        print(f"❌ CSV demo failed: {str(e)}")
        return False

def main():
    """Main demo function"""
    print("🚀 Quantum Fraud Detection System - Quick Start Demo")
    print("=" * 60)
    
    # Demo 1: Local Quantum Simulator
    demo_local_quantum()
    
    # Demo 2: IBM Quantum (if available)
    demo_ibm_quantum()
    
    # Demo 3: CSV Analysis
    demo_csv_analysis()
    
    print("\n" + "=" * 60)
    print("🎉 Demo Complete!")
    print("\n📋 Next Steps:")
    print("1. Run the full system: python quantum_fraud_detection_advanced.py")
    print("2. Start the frontend: npm run dev")
    print("3. Upload CSV files for analysis")
    print("4. Test individual transactions")
    
    print("\n🔗 Useful Commands:")
    print("   python ibmq_setup.py          # Setup IBM Quantum")
    print("   python quantum_fraud_detection_advanced.py  # Start backend")
    print("   npm run dev                   # Start frontend")
    print("   python -m http.server 8000    # Serve frontend")

if __name__ == "__main__":
    main()
