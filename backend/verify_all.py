#!/usr/bin/env python
"""
Complete end-to-end test of the Web Log Analyzer
"""
import sys
import json
import os

print("=" * 70)
print("WEB LOG ANALYZER - COMPLETE VERIFICATION TEST")
print("=" * 70)

# Test 1: Import check
print("\n[TEST 1] Checking imports...")
try:
    from analyzer_core import analyze_log_file
    print("✅ analyzer_core imported successfully")
except ImportError as e:
    print(f"❌ Import failed: {e}")
    sys.exit(1)

# Test 2: Log file check
print("\n[TEST 2] Checking test log file...")
test_file = 'uploads/test.log'
if not os.path.exists(test_file):
    print(f"❌ File not found: {test_file}")
    sys.exit(1)

file_size = os.path.getsize(test_file)
print(f"✅ Test log file found: {file_size} bytes")

# Test 3: Analyze log file
print("\n[TEST 3] Analyzing log file...")
try:
    result = analyze_log_file(test_file)
    print("✅ Analysis completed successfully")
except Exception as e:
    print(f"❌ Analysis failed: {e}")
    sys.exit(1)

# Test 4: Validate results
print("\n[TEST 4] Validating results...")
required_keys = ["start_time", "end_time", "processing_time_sec", "total_requests", "status_codes", "errors"]
for key in required_keys:
    if key not in result:
        print(f"❌ Missing key in result: {key}")
        sys.exit(1)
print("✅ All required keys present")

# Test 5: Display results
print("\n" + "=" * 70)
print("ANALYSIS RESULTS")
print("=" * 70)
print(json.dumps(result, indent=2))

# Test 6: Summary
print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"Total Requests Processed: {result['total_requests']}")
print(f"Processing Time: {result['processing_time_sec']} seconds")
print(f"Status Codes Distribution:")
for status, count in sorted(result['status_codes'].items()):
    print(f"  {status}: {count} requests")
print(f"Errors Found: {len(result['errors'])}")

if result['errors']:
    print("\nError Details:")
    for err in result['errors'][:5]:  # Show first 5 errors
        print(f"  Line {err['line']}: {err['error']}")

print("\n" + "=" * 70)
print("✅ ALL TESTS PASSED! Project is working correctly.")
print("=" * 70)
