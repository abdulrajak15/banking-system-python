"""
Banking System - Console App
Cognetix Technology Internship | Project 1 (Level 1)
Author  : Shaik Abdul Rajak
Language: Python 3.x
Storage : account.json
"""

import json
import os
from datetime import datetime

# ─────────────────────────────────────────────
#  FILE PATH
# ─────────────────────────────────────────────
ACCOUNT_FILE = "account.json"


# ─────────────────────────────────────────────
#  FILE HANDLING FUNCTIONS
# ─────────────────────────────────────────────
def read_balance() -> dict:
    """Read account data from JSON file.
    Creates file with balance=0 if it does not exist.
    """
    if not os.path.exists(ACCOUNT_FILE):
        initial = {"balance": 0.0, "transactions": []}
        write_data(initial)
        return initial

    try:
        with open(ACCOUNT_FILE, "r") as f:
            data = json.load(f)
        return data
    except (json.JSONDecodeError, KeyError):
        print("[ERROR] Account file is corrupted. Resetting to 0.")
        initial = {"balance": 0.0, "transactions": []}
        write_data(initial)
        return initial


def write_data(data: dict) -> None:
    """Write account data to JSON file."""
    with open(ACCOUNT_FILE, "w") as f:
        json.dump(data, f, indent=4)


def log_transaction(data: dict, txn_type: str, amount: float) -> None:
    """Append a transaction record to the data dict."""
    record = {
        "type"     : txn_type,
        "amount"   : amount,
        "balance"  : data["balance"],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    data["transactions"].append(record)


# ─────────────────────────────────────────────
#  BANKING OPERATIONS
# ─────────────────────────────────────────────
def deposit(data: dict) -> None:
    """Deposit a positive amount into the account."""
    print("\n── DEPOSIT ──────────────────────")
    try:
        amount = float(input("  Enter amount to deposit : ₹"))
    except ValueError:
        print("  [ERROR] Invalid input. Please enter a numeric value.")
        return

    if amount <= 0:
        print("  [ERROR] Deposit amount must be greater than zero.")
        return

    data["balance"] += amount
    log_transaction(data, "DEPOSIT", amount)
    write_data(data)
    print(f"  [SUCCESS] ₹{amount:,.2f} deposited successfully.")
    print(f"  Current Balance : ₹{data['balance']:,.2f}")


def withdraw(data: dict) -> None:
    """Withdraw a positive amount if sufficient balance exists."""
    print("\n── WITHDRAW ─────────────────────")
    try:
        amount = float(input("  Enter amount to withdraw: ₹"))
    except ValueError:
        print("  [ERROR] Invalid input. Please enter a numeric value.")
        return

    if amount <= 0:
        print("  [ERROR] Withdrawal amount must be greater than zero.")
        return

    if amount > data["balance"]:
        print(f"  [ERROR] Insufficient balance. Available: ₹{data['balance']:,.2f}")
        return

    data["balance"] -= amount
    log_transaction(data, "WITHDRAW", amount)
    write_data(data)
    print(f"  [SUCCESS] ₹{amount:,.2f} withdrawn successfully.")
    print(f"  Current Balance : ₹{data['balance']:,.2f}")


def check_balance(data: dict) -> None:
    """Display the current account balance."""
    print("\n── ACCOUNT BALANCE ──────────────")
    print(f"  Current Balance : ₹{data['balance']:,.2f}")


def view_transactions(data: dict) -> None:
    """Display last 10 transactions."""
    print("\n── TRANSACTION HISTORY ──────────")
    txns = data.get("transactions", [])
    if not txns:
        print("  No transactions found.")
        return

    recent = txns[-10:]          # show last 10
    print(f"  {'#':<4} {'Type':<10} {'Amount':>12} {'Balance':>12}  Timestamp")
    print("  " + "-" * 60)
    for i, t in enumerate(recent, 1):
        print(
            f"  {i:<4} {t['type']:<10} ₹{t['amount']:>10,.2f} "
            f"₹{t['balance']:>10,.2f}  {t['timestamp']}"
        )


# ─────────────────────────────────────────────
#  MENU
# ─────────────────────────────────────────────
def display_menu() -> None:
    print("\n" + "=" * 40)
    print("     COGNETIX BANKING SYSTEM")
    print("=" * 40)
    print("  1. Deposit Money")
    print("  2. Withdraw Money")
    print("  3. Check Balance")
    print("  4. Transaction History")
    print("  5. Exit")
    print("=" * 40)


def main() -> None:
    print("\nWelcome to Cognetix Banking System!")
    data = read_balance()
    print(f"Account loaded. Current Balance: ₹{data['balance']:,.2f}")

    while True:
        display_menu()
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "1":
            deposit(data)
        elif choice == "2":
            withdraw(data)
        elif choice == "3":
            check_balance(data)
        elif choice == "4":
            view_transactions(data)
        elif choice == "5":
            print("\nThank you for using Cognetix Banking System. Goodbye!\n")
            break
        else:
            print("  [ERROR] Invalid choice. Please enter a number between 1 and 5.")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    main()
