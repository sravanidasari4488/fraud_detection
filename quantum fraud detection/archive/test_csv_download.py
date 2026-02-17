#!/usr/bin/env python3
"""
Test script to verify CSV download functionality
"""

import requests
import json

def test_csv_download():
    """Test the CSV download functionality"""
    
    print("🧪 Testing CSV Download Functionality...")
    print("=" * 50)
    
    # Test 1: Start transaction generation
    print("1. Starting transaction generation...")
    try:
        response = requests.post(
            "http://localhost:5000/api/transactions/start",
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            print("✅ Transaction generation started successfully")
        else:
            print(f"❌ Failed to start transaction generation: {response.status_code}")
            return
    except Exception as e:
        print(f"❌ Error starting transaction generation: {e}")
        return
    
    # Wait for some transactions to be generated
    import time
    print("2. Waiting for transactions to be generated...")
    time.sleep(10)  # Wait 10 seconds
    
    # Test 2: Stop transaction generation
    print("3. Stopping transaction generation...")
    try:
        response = requests.post(
            "http://localhost:5000/api/transactions/stop",
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            print("✅ Transaction generation stopped successfully")
        else:
            print(f"❌ Failed to stop transaction generation: {response.status_code}")
    except Exception as e:
        print(f"❌ Error stopping transaction generation: {e}")
    
    # Test 3: Download CSV
    print("4. Testing CSV download...")
    try:
        response = requests.get("http://localhost:5000/api/transactions/download")
        
        if response.status_code == 200:
            data = response.json()
            print("✅ CSV download successful!")
            print(f"   Filename: {data['filename']}")
            print(f"   Transaction count: {data['count']}")
            
            # Show first few lines of CSV data
            csv_lines = data['data'].split('\n')
            print("\n📄 First few lines of CSV data:")
            for i, line in enumerate(csv_lines[:5]):  # Show first 5 lines
                print(f"   Line {i+1}: {line}")
            
        else:
            print(f"❌ Failed to download CSV: {response.status_code}")
            if response.status_code == 404:
                print("   No transactions available for download")
    except Exception as e:
        print(f"❌ Error downloading CSV: {e}")
    
    print("=" * 50)
    print("🎉 CSV download test completed!")

if __name__ == "__main__":
    test_csv_download()


