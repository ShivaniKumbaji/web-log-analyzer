from analyzer_core import analyze_log_file
import json
import time

print('=' * 70)
print('Testing with LARGE log file (big_server.log - 7.22 MB)')
print('=' * 70)
print('Please wait...\n')

start = time.time()
result = analyze_log_file('uploads/big_server.log')
elapsed = time.time() - start

print(f'Processing took: {elapsed:.2f} seconds')
print(f'Backend reported time: {result["processing_time_sec"]} seconds')
print(f'\nTotal requests processed: {result["total_requests"]}')
print('\nStatus codes distribution:')
for status in sorted(result['status_codes'].keys()):
    count = result["status_codes"][status]
    percentage = (count / result["total_requests"] * 100) if result["total_requests"] > 0 else 0
    print(f'  {status}: {count:6d} requests ({percentage:5.1f}%)')
    
print(f'\nMalformed lines: {len(result["errors"])}')

if len(result["errors"]) > 0:
    print('\nFirst few errors:')
    for i, err in enumerate(result["errors"][:3]):
        print(f'  Line {err["line"]}: {err["error"]}')
