import csv
import time
from pathlib import Path

from triage import triage

IN_FILE = Path("support_tickets/support_tickets.csv")
OUT_FILE = Path("support_tickets/my_output.csv")
COLUMNS = ["issue", "subject", "company", "response",
           "product_area", "status", "request_type", "justification"]
STATUS = {"reply": "Replied", "escalate": "Escalated"}


def process_row(row):
    ticket = (
        f"Company: {row.get('Company', '')}\n"
        f"Subject: {row.get('Subject', '')}\n"
        f"Issue: {row.get('Issue', '')}"
    )
    try:
        r = triage(ticket)
    except Exception as e:
        print(f"  Failed: {type(e).__name__}: {str(e)[:150]}")
        r = {
            "action": "escalate",
            "response": "A human agent will follow up with you shortly.",
            "product_area": "",
            "request_type": "product_issue",
            "justification": "Automatic processing failed, so the ticket was escalated for safety.",
        }
    return {
        "issue": row.get("Issue", ""),
        "subject": row.get("Subject", ""),
        "company": row.get("Company", ""),
        "response": r.get("response", ""),
        "product_area": r.get("product_area", ""),
        "status": STATUS.get(r.get("action"), "Escalated"),
        "request_type": r.get("request_type", ""),
        "justification": r.get("justification", ""),
    }


def main():
    with IN_FILE.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    with OUT_FILE.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        for n, row in enumerate(rows, start=1):
            writer.writerow(process_row(row))
            print(f"Done {n}/{len(rows)}")
            time.sleep(1)  # be gentle with the free-tier limits

    print(f"Saved results to {OUT_FILE}")


if __name__ == "__main__":
    main()