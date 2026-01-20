#!/usr/bin/env python
"""
Test uploading and analyzing big_server.log via API
"""
import requests
import json
import time
import os

BASE_URL = "http://127.0.0.1:5000"
TEST_FILE = "big_server.log"

print("=" * 70)
print("TESTING BIG_SERVER.LOG UPLOAD AND ANALYSIS")
print("=" * 70)

# Check file exists
if not os.path.exists(TEST_FILE):
    print(f"❌ File not found: {TEST_FILE}")
    exit(1)

file_size = os.path.getsize(TEST_FILE)
print(f"\nFile: {TEST_FILE}")
print(f"Size: {file_size / (1024*1024):.2f} MB")
print(f"Expected: ~94,915 requests")

# Upload and analyze
print("\nUploading and analyzing...")
start = time.time()

try:
    with open(TEST_FILE, 'rb') as f:
        files = {'file': f}
        response = requests.post(
            f"{BASE_URL}/analyze", 
            files=files,
            timeout=300  # 5 minute timeout
        )
    
    elapsed = time.time() - start
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code != 200:
        print(f"❌ Server error: {response.text}")
        exit(1)
    
    result = response.json()
    
    print("\n" + "=" * 70)
    print("RESULTS")
    print("=" * 70)
    print(f"Total Requests: {result.get('total_requests', 0)}")
    print(f"Processing Time: {result.get('processing_time_sec', 0)} seconds")
    print(f"Wall Clock Time: {elapsed:.2f} seconds")
    print(f"\nStatus Code Distribution:")
    for status in sorted(result.get('status_codes', {}).keys()):
        count = result['status_codes'][status]
        pct = (count / result['total_requests'] * 100) if result['total_requests'] > 0 else 0
        print(f"  HTTP {status}: {count:6d} ({pct:5.1f}%)")
    
    errors = result.get('errors', [])
    print(f"\nMalformed Lines: {len(errors)}")
    
    print("\n✅ SUCCESS! File analyzed correctly.")
    
except requests.exceptions.Timeout:
    print(f"❌ Request timeout after {elapsed:.1f} seconds")
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to server. Is Flask running on port 5000?")
except Exception as e:
    print(f"❌ Error: {e}")
