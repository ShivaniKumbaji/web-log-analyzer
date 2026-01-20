from analyzer_core import analyze_log_file
import time

print('=' * 70)
print('TESTING WITH LARGE FILE: big_server.log')
print('=' * 70)

start = time.time()
result = analyze_log_file('big_server.log')
elapsed = time.time() - start

print(f'\nProcessing Time: {elapsed:.3f} seconds')
print(f'Backend Time: {result.get("processing_time_sec", "N/A")} seconds')
print(f'\nTotal Requests: {result.get("total_requests", 0)}')

status_codes = result.get("status_codes", {})
print('\nStatus Code Distribution:')
for code in sorted(status_codes.keys()):
    count = status_codes[code]
    pct = (count / result.get("total_requests", 1) * 100)
    print(f'  HTTP {code}: {count:8d} ({pct:5.1f}%)')

errors = result.get("errors", [])
print(f'\nMalformed Lines: {len(errors)}')
