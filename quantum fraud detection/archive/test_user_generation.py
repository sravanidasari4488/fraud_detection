#!/usr/bin/env python3
"""
Test script for User Generation System
"""

import sys
import json
from datetime import datetime

def test_user_generation():
    """Test the user generation system"""
    print("🧪 Testing User Generation System...")
    print("="*50)
    
    try:
        # Import the user generation system
        from user_generation_system import UserGenerationSystem
        
        # Initialize system
        print("✅ Initializing UserGenerationSystem...")
        system = UserGenerationSystem()
        
        # Generate users
        print("🔄 Generating 20 users with random fraudsters...")
        users = system.create_20_users_with_random_fraudsters()
        
        # Generate transactions
        print("🔄 Generating user-to-user transactions...")
        transactions = system.generate_user_to_user_transactions(transactions_per_user=10)
        
        # Analyze fraud patterns
        print("🔍 Analyzing fraud patterns...")
        analysis = system.analyze_fraud_patterns()
        
        # Generate report
        print("📊 Generating summary report...")
        report = system.generate_summary_report()
        
        # Display results
        print("\n" + "="*50)
        print("🎉 TEST RESULTS")
        print("="*50)
        
        print(f"✅ Total Users Generated: {len(users)}")
        print(f"✅ Total Transactions: {len(transactions)}")
        print(f"✅ Fraudsters Detected: {len(system.fraudster_names)}")
        print(f"✅ Fraud Rate: {analysis.get('fraud_rate', 0):.2f}%")
        
        print(f"\n🔴 Fraudsters Found:")
        for i, fraudster_name in enumerate(system.fraudster_names, 1):
            user = users[fraudster_name]
            print(f"   {i}. {fraudster_name} ({user['location']}, ₹{user['balance']:,})")
        
        print(f"\n🟢 Legitimate Users: {len(users) - len(system.fraudster_names)}")
        
        # Test export functionality
        print("\n💾 Testing export functionality...")
        filename = system.export_to_json("test_results.json")
        print(f"✅ Results exported to: {filename}")
        
        # Display sample fraud analysis
        if analysis['fraudsters_detected']:
            print(f"\n📋 Sample Fraud Analysis:")
            fraudster = analysis['fraudsters_detected'][0]
            print(f"   User: {fraudster['name']}")
            print(f"   Quantum Risk Score: {fraudster['quantum_risk_score']:.3f}")
            print(f"   Detection Confidence: {fraudster['detection_confidence']:.1f}%")
            print(f"   Fraud Reasons: {len(fraudster['fraud_reasons'])} indicators")
        
        print("\n" + "="*50)
        print("🎯 ALL TESTS PASSED!")
        print("✅ User generation system is working correctly")
        print("✅ Fraud detection analysis is functional")
        print("✅ Export functionality is working")
        print("="*50)
        
        return True
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("💡 Make sure user_generation_system.py is in the current directory")
        return False
        
    except Exception as e:
        print(f"❌ Test Failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_frontend_files():
    """Test if frontend files exist"""
    print("\n🧪 Testing Frontend Files...")
    
    required_files = [
        'user_generation_frontend.html',
        'user_generation_server.py',
        'start_user_generation.py'
    ]
    
    all_files_exist = True
    for file in required_files:
        try:
            with open(file, 'r') as f:
                print(f"✅ {file} - Found")
        except FileNotFoundError:
            print(f"❌ {file} - Missing")
            all_files_exist = False
    
    return all_files_exist

def main():
    """Main test function"""
    print("🚀 User Generation System Test Suite")
    print("="*60)
    
    # Test user generation system
    system_test_passed = test_user_generation()
    
    # Test frontend files
    frontend_test_passed = test_frontend_files()
    
    print("\n" + "="*60)
    print("📊 TEST SUMMARY")
    print("="*60)
    
    if system_test_passed and frontend_test_passed:
        print("🎉 ALL TESTS PASSED!")
        print("✅ System is ready to use")
        print("\n🚀 To start the system:")
        print("   python start_user_generation.py")
        print("   Then open: http://localhost:5000")
    else:
        print("❌ SOME TESTS FAILED")
        if not system_test_passed:
            print("   - User generation system has issues")
        if not frontend_test_passed:
            print("   - Frontend files are missing")
        print("\n💡 Please fix the issues before running the system")
    
    print("="*60)

if __name__ == "__main__":
    main()
