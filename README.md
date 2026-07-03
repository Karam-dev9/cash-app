# Cash App - Rule-Based Payment System

A desktop payment application built with Python and Tkinter, simulating core mobile banking features such as PIN authentication, bill payments, and money transfers using a rule-based validation system.

## Overview

This project simulates a simplified digital wallet / payment app. Users log in with a PIN, view their balance, pay bills across several categories (education, telecom, water, electricity, government services), and transfer money to other accounts. All validation (PIN checks, ID length checks, balance checks) is handled through a small rule-based knowledge base rather than a database.

## Features

- **PIN-based login** — authenticates users against a set of valid PINs
- **Personalized dashboard** — displays the logged-in user's name and current balance
- **Bill payments** — supports 5 bill categories, each requiring a valid national ID
- **Balance validation** — prevents payments that exceed the user's available balance
- **Money transfer** — send funds to another phone number with balance validation
- **Input validation** — handles invalid or non-numeric amounts gracefully with clear error messages
- **Explanation facility** — centralized, human-readable messages for every success/failure case

## How It Works

The app is built around a simple rule-based system:

1. **Rules** — a dictionary defining valid PINs, bill ID length requirements, and validation logic
2. **Facts** — a dictionary of user accounts (name, ID, balance) used as the "database"
3. **Explanations** — a dictionary of human-readable messages tied to each outcome (success or failure)

When a user interacts with the app, their input is checked against the rules, and the appropriate explanation is shown based on the result — similar in spirit to a basic expert system.

## Tech Stack

- **Python**
- **Tkinter** — GUI framework (built into Python's standard library)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/Karam-dev9/cash-app.git
cd cash-app
```

2. No additional dependencies needed — Tkinter comes pre-installed with Python.

## Usage

Run the application:
```bash
python cash_app.py
```

### Demo Login PINs

| PIN | User |
|-----|------|
| 1234 | Alex |
| 2626 | Jordan |
| 2222 | Taylor |

*Note: This is a demo application using placeholder data — no real accounts, banking systems, or personal information are involved.*

## Files

| File | Description |
|------|--------------|
| `cash_app.py` | Main application file containing all GUI logic and rule-based validation |

## Notes

- All user data (names, balances, IDs) is placeholder/demo data for demonstration purposes only
- The "Scan QR Code" button is a UI placeholder and is not yet functional
- National ID validation only checks length (minimum 8 digits), not actual ID format or authenticity
- Balances reset each time the app restarts since there is no persistent storage (database or file)

## Limitations

- No persistent storage — all balance changes are lost when the app closes
- No real payment processing, security encryption, or backend — this is a UI/logic simulation only
- PIN storage is not securely hashed since this is a demo, not a production system

## Future Improvements

- Add persistent storage (SQLite or JSON file) to save balances between sessions
- Implement the QR code scanning feature
- Add transaction history for each user
- Add proper password/PIN hashing for realistic security practices
- Add input masking and formatting for currency fields
