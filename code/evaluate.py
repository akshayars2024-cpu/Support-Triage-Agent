import csv
import time
from pathlib import Path

from batch import process_row

SAMPLE_FILE = Path("support_tickets/sample_support_tickets.csv")


def main():
    with SAMPLE_FILE.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    status_ok = 0
    type_ok = 0
    for n, row in enumerate(rows, start=1):
        result = process_row(row)
        s_match = result["status"] == row["Status"]
        t_match = result["request_type"] == row["Request Type"]
        status_ok += s_match
        type_ok += t_match
        print(f"\n#{n} {row['Issue'][:60]}")
        print(f"  status:       expected {row['Status']:<10} got {result['status']:<10} {'OK' if s_match else 'DIFF'}")
        print(f"  request_type: expected {row['Request Type']:<14} got {result['request_type']:<14} {'OK' if t_match else 'DIFF'}")
        if not s_match:
            print(f"  why: {result['justification']}")
        time.sleep(1)

    total = len(rows)
    print(f"\nStatus correct: {status_ok}/{total}")
    print(f"Request type correct: {type_ok}/{total}")


if __name__ == "__main__":
    main()