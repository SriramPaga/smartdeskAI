import csv  # [web:7]
import os
from datetime import datetime  # [web:7]
from collections import Counter

LOG_FILE = "ticket_logs.csv"


def log_ticket(ticket_dict: dict) -> None:
    """
    Append ticket details to ticket_logs.csv.
    Creates the file with headers if it does not exist or is empty. [web:7][web:13]
    Expected keys: Date, Category, Priority, Sentiment.
    """
    fieldnames = ["Date", "Category", "Priority", "Sentiment"]

    try:
        file_exists = os.path.exists(LOG_FILE)  # [web:13]
        with open(LOG_FILE, mode="a", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)  # [web:7]

            # If file is new or empty, write header once. [web:10]
            if not file_exists or csvfile.tell() == 0:
                writer.writeheader()

            # Ensure Date is set if not provided
            if "Date" not in ticket_dict or not ticket_dict["Date"]:
                ticket_dict["Date"] = datetime.now().isoformat()  # [web:7]

            # Filter to known fields only to avoid KeyError
            safe_row = {key: ticket_dict.get(key, "") for key in fieldnames}
            writer.writerow(safe_row)
    except Exception as e:
        print(f"[ANALYTICS ERROR] Failed to log ticket: {e}")


if __name__ == "__main__":
    sample_ticket = {
        "Date": "",
        "Category": "Infrastructure",
        "Priority": "High",
        "Sentiment": -0.8,
    }
    log_ticket(sample_ticket)
    print(f"Sample ticket logged to {LOG_FILE}")

import csv
from collections import Counter

def summarize_tickets():
    counts = Counter()
    try:
        with open(LOG_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                counts[row.get("Category", "Unknown")] += 1
        print("Ticket count by category:")
        for cat, c in counts.items():
            print(f"  {cat}: {c}")
    except FileNotFoundError:
        print("No ticket_logs.csv found yet. Create some tickets first.")

import csv
from collections import Counter

def summarize_tickets():
    counts = Counter()
    try:
        with open(LOG_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                counts[row.get("Category", "Unknown")] += 1
        print("Ticket count by category:")
        for cat, c in counts.items():
            print(f"  {cat}: {c}")
    except FileNotFoundError:
        print("No ticket_logs.csv found yet. Create some tickets first.")
