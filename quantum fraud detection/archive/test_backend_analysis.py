import requests
import json

def test_backend_comprehensive_analysis():
    """Test the comprehensive fraudster analysis from the backend"""
    
    # Get data from your backend
    r = requests.post('http://localhost:5000/api/user-fraud-detection/generate', 
                     headers={'Content-Type': 'application/json'})
    
    data = r.json()
    
    print("🔍 COMPREHENSIVE FRAUDSTER ANALYSIS FROM YOUR BACKEND")
    print("=" * 70)
    
    comprehensive = data['results']['comprehensive_analysis']
    
    print(f"📊 OVERALL STATISTICS:")
    print(f"   • Analysis Timestamp: {comprehensive['analysis_timestamp']}")
    print(f"   • Total Transactions: {comprehensive['total_analysis']['total_transactions']}")
    print(f"   • Total Fraud Transactions: {comprehensive['total_analysis']['total_fraud_transactions']}")
    print(f"   • Overall Fraud Rate: {comprehensive['total_analysis']['overall_fraud_rate']:.1f}%")
    print(f"   • Quantum Algorithm Version: {comprehensive['total_analysis']['quantum_algorithm_version']}")
    print(f"   • Quantum Processing Time: {comprehensive['total_analysis']['quantum_processing_time']}")
    
    print(f"\n🔴 TOP 5 FRAUDSTERS IDENTIFIED BY QUANTUM ANALYSIS:")
    print("-" * 70)
    
    for i, fraudster in enumerate(comprehensive['top_fraudsters'], 1):
        print(f"\n{i}. {fraudster['user_name']}")
        print(f"   🎯 Risk Score: {fraudster['risk_score']*100:.1f}%")
        print(f"   📊 Transactions: {fraudster['total_transactions']} total, {fraudster['fraud_transactions']} fraud ({fraudster['fraud_rate']:.1f}%)")
        print(f"   💰 Total Amount: ₹{fraudster['total_amount']:,.0f}")
        print(f"   🧠 Average Quantum Score: {fraudster['avg_quantum_score']*100:.1f}%")
        
        # Show quantum analysis details
        quantum = fraudster['quantum_analysis']
        print(f"   ⚛️ QUANTUM ANALYSIS:")
        print(f"      • Entanglement Score: {quantum['quantum_entanglement_score']*100:.1f}%")
        print(f"      • Superposition Detection: {quantum['quantum_superposition_detection']}")
        print(f"      • Measurement Collapse: {quantum['quantum_measurement_collapse']}")
        print(f"      • Algorithm Confidence: {quantum['quantum_algorithm_confidence']:.1f}%")
        print(f"      • Circuit Depth: {quantum['quantum_circuit_depth']}")
        print(f"      • Error Correction: {quantum['quantum_error_correction']}")
        print(f"      • Coherence Time: {quantum['quantum_coherence_time']}")
        
        # Show fraud explanation
        if fraudster['fraud_explanation']:
            print(f"   🚨 QUANTUM FRAUD EXPLANATION:")
            for explanation in fraudster['fraud_explanation']:
                print(f"      • {explanation}")
        
        # Show timestamps
        if fraudster['first_transaction_time']:
            print(f"   ⏰ ACTIVITY TIMELINE:")
            print(f"      • First Transaction: {fraudster['first_transaction_time']}")
            print(f"      • Last Transaction: {fraudster['last_transaction_time']}")
            if fraudster['activity_duration']:
                print(f"      • Activity Duration: {fraudster['activity_duration']}")
    
    print(f"\n✅ QUANTUM ANALYSIS COMPLETE!")
    print(f"🎯 Quantum algorithm successfully identified {len(comprehensive['top_fraudsters'])} fraudsters")
    print(f"📈 Based on quantum analysis of {comprehensive['total_analysis']['total_transactions']} transactions")
    print(f"⚛️ Quantum processing completed in {comprehensive['total_analysis']['quantum_processing_time']}")

if __name__ == "__main__":
    test_backend_comprehensive_analysis()
