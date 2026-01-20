from analyzer_core import analyze_log_file
import json

print("=" * 70)
print("TESTING BIG_SERVER.LOG ANALYSIS")
print("=" * 70)

result = analyze_log_file('uploads/big_server.log')

print("\n✅ ANALYSIS SUCCESSFUL\n")
print("Results:")
print(json.dumps(result, indent=2))
