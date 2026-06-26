# 🏦 Banking System — Console App
**Cognetix Technology Internship | Level 1 — Project 1**

---

## Purpose
A console-based banking application that lets users **Deposit**, **Withdraw**, and **Check Balance** with persistent storage using a JSON file.

---

## Features
| Feature | Description |
|---|---|
| Deposit | Add money to account with validation |
| Withdraw | Deduct money; blocks if balance is insufficient |
| Check Balance | View current balance instantly |
| Transaction History | Shows last 10 operations with timestamps |
| Persistent Storage | Balance saved in `account.json` — survives restarts |
| Input Validation | Handles non-numeric input, negative amounts, overdraft |

---

## Folder Structure
```
banking_app/
├── bank.py          ← Main script
├── account.json     ← Auto-created balance file
└── README.md        ← This file
```

---

## How to Run

### 1. Make sure Python 3.x is installed
```bash
python --version
```

### 2. Navigate to the project folder
```bash
cd banking_app
```

### 3. Run the script
```bash
python bank.py
```

---

## Sample Input / Output

```
Welcome to Cognetix Banking System!
Account loaded. Current Balance: ₹0.00

========================================
     COGNETIX BANKING SYSTEM
========================================
  1. Deposit Money
  2. Withdraw Money
  3. Check Balance
  4. Transaction History
  5. Exit
========================================
  Enter your choice (1-5): 1

── DEPOSIT ──────────────────────
  Enter amount to deposit : ₹5000
  [SUCCESS] ₹5,000.00 deposited successfully.
  Current Balance : ₹5,000.00

  Enter your choice (1-5): 2

── WITHDRAW ─────────────────────
  Enter amount to withdraw: ₹2000
  [SUCCESS] ₹2,000.00 withdrawn successfully.
  Current Balance : ₹3,000.00

  Enter your choice (1-5): 2

── WITHDRAW ─────────────────────
  Enter amount to withdraw: ₹9999
  [ERROR] Insufficient balance. Available: ₹3,000.00

  Enter your choice (1-5): 3

── ACCOUNT BALANCE ──────────────
  Current Balance : ₹3,000.00
```

---

## Error Handling Covered
- Non-numeric input (e.g., typing `"abc"`)
- Negative or zero amount
- Withdrawal exceeding balance
- Corrupted or missing `account.json`

---

## Technologies Used
- **Language**: Python 3.x
- **Modules**: `json`, `os`, `datetime` (all built-in)
- **Storage**: `account.json`

---

## GitHub Submission Checklist
- [x] `bank.py` — main script
- [x] `account.json` — balance storage file
- [x] `README.md` — documentation
- [ ] Screenshots of deposit, withdraw, balance check *(add after running)*
