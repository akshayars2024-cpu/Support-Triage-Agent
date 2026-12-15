import sys
from triage import triage

print("Support Triage Agent. Type q to quit.\n")
while True:
    ticket = input("Ticket: ").strip()
    if ticket.lower() in ("q", "quit", "exit"):
        break
    if not ticket:
        continue
    try:
        r = triage(ticket)
    except Exception as e:
        print(f"Error: {type(e).__name__}. Escalate to a human.\n")
        continue
    print("-" * 60)
    print(f"Type:      {r.get('request_type')}")
    print(f"Area:      {r.get('product_area') or '-'}")
    print(f"Urgency:   {r.get('urgency')}   Risk: {r.get('risk')}")
    print(f"Action:    {r.get('action').upper()}")
    print(f"Reply:     {r.get('response')}")
    print(f"Sources:   {', '.join(r.get('sources') or []) or '-'}")
    print(f"Reason:    {r.get('justification')}")
    print("-" * 60 + "\n")
sys.exit(0)