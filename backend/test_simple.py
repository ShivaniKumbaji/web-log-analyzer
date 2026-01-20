#!/usr/bin/env python
import urllib.request
import json
import time
import os

# Wait for server
time.sleep(2)

# Test 1: Test home endpoint
print("=" * 50)
print("TEST 1: Home Endpoint")
print("=" * 50)
try:
    response = urllib.request.urlopen('http://127.0.0.1:5000/', timeout=5)
    data = response.read().decode()
    print(f"Status: {response.status}")
    print(f"Response: {data}")
except Exception as e:
    print(f"ERROR: {e}")

# Test 2: Upload file
print("\n" + "=" * 50)
print("TEST 2: Upload and Analyze")
print("=" * 50)
try:
    import urllib.request
    import io
    
    # Read the file
    with open('uploads/test.log', 'rb') as f:
        file_data = f.read()
    
    # Create multipart form data
    boundary = '----FormBoundary7MA4YWxkTrZu0gW'
    body = io.BytesIO()
    
    # Add file field
    body.write(f'--{boundary}\r\n'.encode())
    body.write(b'Content-Disposition: form-data; name="file"; filename="test.log"\r\n')
    body.write(b'Content-Type: text/plain\r\n\r\n')
    body.write(file_data)
    body.write(b'\r\n')
    body.write(f'--{boundary}--\r\n'.encode())
    
    body_bytes = body.getvalue()
    
    # Make request
    req = urllib.request.Request(
        'http://127.0.0.1:5000/analyze',
        data=body_bytes,
        headers={
            'Content-Type': f'multipart/form-data; boundary={boundary}'
        },
        method='POST'
    )
    
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode())
        print(f"Status: {response.status}")
        print(f"\nResponse:")
        print(json.dumps(result, indent=2))
        
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
