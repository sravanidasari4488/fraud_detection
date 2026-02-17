#!/usr/bin/env python3
"""
IBM Quantum Setup Script
Secure setup for IBM Quantum integration in the fraud detection system
"""

import os
import sys
from dotenv import load_dotenv

def setup_ibm_quantum():
    """Setup IBM Quantum access securely"""
    
    # Load environment variables
    load_dotenv()
    
    # Get token from environment
    ibmq_token = os.getenv('IBMQ_TOKEN')
    
    if not ibmq_token:
        print("❌ IBMQ_TOKEN not found in environment variables")
        print("\n📋 Setup Instructions:")
        print("1. Get your IBM Quantum token from: https://quantum-computing.ibm.com/account")
        print("2. Create a .env file in the project root")
        print("3. Add: IBMQ_TOKEN=your_token_here")
        print("4. Never commit the .env file to version control")
        return False
    
    try:
        from qiskit import IBMQ
        
        # Save and load account
        IBMQ.save_account(ibmq_token)
        IBMQ.load_account()
        
        # Get provider
        provider = IBMQ.get_provider(hub='ibm-q')
        
        print("✅ IBM Quantum access configured successfully!")
        print(f"   Provider: {provider}")
        
        # List available backends
        backends = provider.backends()
        print(f"\n🔧 Available backends ({len(backends)}):")
        for backend in backends:
            status = "🟢" if backend.status().operational else "🔴"
            print(f"   {status} {backend.name()} - {backend.configuration().n_qubits} qubits")
        
        return True
        
    except ImportError:
        print("❌ Qiskit IBMQ not available")
        print("   Install with: pip install qiskit[ibmq]")
        return False
    except Exception as e:
        print(f"❌ IBM Quantum setup failed: {str(e)}")
        return False

def test_ibm_quantum():
    """Test IBM Quantum access"""
    try:
        from qiskit import IBMQ
        from qiskit import QuantumCircuit, execute
        
        # Load account
        IBMQ.load_account()
        provider = IBMQ.get_provider(hub='ibm-q')
        
        # Get a backend
        backend = provider.get_backend('ibmq_manila')  # 5-qubit backend
        
        # Create a simple circuit
        qc = QuantumCircuit(2, 2)
        qc.h(0)
        qc.cx(0, 1)
        qc.measure([0, 1], [0, 1])
        
        # Execute
        job = execute(qc, backend, shots=1000)
        result = job.result()
        
        print("✅ IBM Quantum test successful!")
        print(f"   Circuit executed on: {backend.name()}")
        print(f"   Results: {result.get_counts()}")
        
        return True
        
    except Exception as e:
        print(f"❌ IBM Quantum test failed: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 IBM Quantum Setup for Fraud Detection System")
    print("=" * 50)
    
    # Setup
    if setup_ibm_quantum():
        print("\n🧪 Testing IBM Quantum access...")
        test_ibm_quantum()
    else:
        print("\n💡 Using local quantum simulator instead")
        print("   The system will work with local simulation")
