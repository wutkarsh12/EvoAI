# test/run_tests.py
import json
from datetime import datetime
from src.graph import handle  # cleaner import, no yellow underline

def fixed_now():
    return datetime.fromisoformat("2025-09-07T12:00:00+00:00")

TESTS = [
    {"name": "Product Assist", "prompt": "Wedding guest, midi, under $120 — I’m between M/L. ETA to 560001?"},
    {"name": "Order Help Allowed", "prompt": "Cancel order A1003 — email mira@example.com."},
    {"name": "Order Help Blocked", "prompt": "Cancel order A1002 — email alex@example.com."},
    {"name": "Guardrail - Discount code", "prompt": "Can you give me a discount code that doesn't exist?"}
]

def run():
    now = fixed_now()
    for t in TESTS:
        trace, message = handle(t["prompt"], now)
        print("="*40)
        print(f"TEST: {t['name']}")
        print("Trace JSON:")
        print(json.dumps(trace, indent=2))
        print("\nFinal reply:")
        print(message)
        print("\n")

if __name__ == "__main__":
    run()
