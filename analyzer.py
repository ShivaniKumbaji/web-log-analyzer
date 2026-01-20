import logging
from datetime import datetime
import json
import csv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="debug.log"
)

logger = logging.getLogger(__name__)


def parse_log_line(line):
    parts = line.split()

    if len(parts) < 9:
        raise ValueError("Malformed log line")

    ip_address = parts[0]
    timestamp = parts[3][1:]
    method = parts[5][1:]
    endpoint = parts[6]
    status_code = int(parts[8])
    response_size = int(parts[9]) if len(parts) > 9 and parts[9].isdigit() else 0

    return {
        "ip": ip_address,
        "timestamp": timestamp,
        "method": method,
        "endpoint": endpoint,
        "status": status_code,
        "size": response_size
    }


def analyze_log_file(filename):
    results = {
        "total_requests": 0,
        "status_codes": {},
        "errors": [],
        "start_time": datetime.now().isoformat()
    }

    logger.info(f"Starting analysis of {filename}")

    with open(filename, "r", encoding="utf-8", errors="ignore") as file:
        for line_num, line in enumerate(file, 1):
            try:
                parsed = parse_log_line(line)

                results["total_requests"] += 1
                status = parsed["status"]
                results["status_codes"][status] = results["status_codes"].get(status, 0) + 1

                if line_num % 2 == 0:
                    logger.info(f"Processed {line_num} lines")

            except Exception as e:
                logger.warning(f"Error at line {line_num}: {e}")
                results["errors"].append({
                    "line": line_num,
                    "error": str(e),
                    "content": line.strip()
                })

    results["end_time"] = datetime.now().isoformat()
    results["summary"] = {
        "successful_lines": results["total_requests"],
        "error_lines": len(results["errors"])
    }

    logger.info("Analysis completed")

    return results


def export_to_json(results, filename="analysis_result.json"):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"Results exported to {filename}")


def export_to_csv(results, filename="analysis_result.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])
        writer.writerow(["Total Requests", results["total_requests"]])

        for status, count in results["status_codes"].items():
            writer.writerow([f"Status {status}", count])

        writer.writerow([])
        writer.writerow(["Error Line", "Error Message", "Content"])

        for err in results["errors"]:
            writer.writerow([err["line"], err["error"], err["content"]])

    print(f"Results exported to {filename}")


if __name__ == "__main__":
    result = analyze_log_file("sample.log")

    print("\n=== ANALYSIS RESULT ===")
    print("Total Requests:", result["total_requests"])
    print("Status Codes:", result["status_codes"])
    print("Errors Found:", len(result["errors"]))
    print("Start Time:", result["start_time"])
    print("End Time:", result["end_time"])
    print("Summary:", result["summary"])

    print("\n--- Error Details ---")
    for err in result["errors"]:
        print(err)

    export_to_json(result)
    export_to_csv(result)
