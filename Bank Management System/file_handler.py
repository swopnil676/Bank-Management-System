import csv
import os
from account import Account

CSV_FILE = "accounts.csv"
FIELDNAMES = ["acc_no", "name", "acc_type", "deposit"]


def load_accounts():
    """Read all accounts from CSV and return a list of Account objects."""
    accounts = []
    if not os.path.exists(CSV_FILE):
        return accounts
    with open(CSV_FILE, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            acc = Account(
                acc_no=int(row["acc_no"]),
                name=row["name"],
                acc_type=row["acc_type"],
                deposit=float(row["deposit"])
            )
            accounts.append(acc)
    return accounts


def save_accounts(accounts):
    """Write the full list of Account objects back to CSV."""
    with open(CSV_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for acc in accounts:
            writer.writerow({
                "acc_no": acc.acc_no,
                "name": acc.name,
                "acc_type": acc.acc_type,
                "deposit": acc.deposit
            })


def account_exists(acc_no):
    """Check if an account number already exists."""
    accounts = load_accounts()
    return any(acc.acc_no == acc_no for acc in accounts)


def add_account(account):
    """Append a new account to the CSV."""
    accounts = load_accounts()
    accounts.append(account)
    save_accounts(accounts)


def get_account(acc_no):
    """Return a single Account object by account number, or None."""
    accounts = load_accounts()
    for acc in accounts:
        if acc.acc_no == acc_no:
            return acc
    return None


def update_account(updated_acc):
    """Replace an existing account entry with updated data."""
    accounts = load_accounts()
    for i, acc in enumerate(accounts):
        if acc.acc_no == updated_acc.acc_no:
            accounts[i] = updated_acc
            break
    save_accounts(accounts)


def delete_account(acc_no):
    """Remove an account from the CSV by account number."""
    accounts = load_accounts()
    new_accounts = [acc for acc in accounts if acc.acc_no != acc_no]
    accounts = new_accounts
    save_accounts(accounts)