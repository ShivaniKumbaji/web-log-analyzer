import re
import time
import os
from collections import defaultdict
from datetime import datetime

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) - - \[(?P<time>.*?)\] "\S+ \S+ HTTP/\S+" (?P<status>\d{3}) (?P<size>\d+)'
)

DEBUG_MODE = False         # Production mode
DELAY_PER_LINE = 0.002     # 2 ms per line (increase/decrease)

def analyze_log_file(filepath):
    if not os.path.exists(filepath):
        return {"error": "File not found", "total_requests": 0, "status_codes": {}, "errors": []}
    
    start_time = time.time()

    results = {
        "total_requests": 0,
        "status_codes": defaultdict(int),
        "errors": []
    }

    total_lines = sum(1 for _ in open(filepath, "r", encoding="utf-8", errors="ignore"))

    with open(filepath, "r", encoding="utf-8", errors="ignore") as file:
        for line_num, line in enumerate(file, 1):
            if DEBUG_MODE:
                time.sleep(DELAY_PER_LINE)

            line = line.strip()
            match = LOG_PATTERN.search(line)

            if match:
                results["total_requests"] += 1
                status = match.group("status")
                results["status_codes"][status] += 1
            else:
                results["errors"].append({
                    "line": line_num,
                    "error": "Malformed log line",
                    "content": line[:120]
                })

            if DEBUG_MODE and line_num % 5000 == 0:
                print(f"Processed {line_num}/{total_lines} lines...")

    end_time = time.time()

    return {
        "start_time": datetime.fromtimestamp(start_time).isoformat(),
        "end_time": datetime.fromtimestamp(end_time).isoformat(),
        "processing_time_sec": round(end_time - start_time, 3),
        "total_requests": results["total_requests"],
        "status_codes": dict(results["status_codes"]),
        "errors": results["errors"]
    }


