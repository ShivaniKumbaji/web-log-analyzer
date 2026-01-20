#!/usr/bin/env python
import requests
import json
import time

time.sleep(2)  # Wait for server to be ready

try:
    with open('uploads/test.log', 'rb') as f:
        files = {'file': f}
        response = requests.post('http://127.0.0.1:5000/analyze', files=files, timeout=30)
        
    print("Status Code:", response.status_code)
    print("\nResponse:")
    result = response.json()
    print(json.dumps(result, indent=2))
    
except Exception as e:
    print(f"Error: {e}")
