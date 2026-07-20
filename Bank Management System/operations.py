from account import Account
from file_handler import (
    load_accounts, add_account, get_account,
    update_account, delete_account, account_exists
)

MIN_SAVING = 500
MIN_CURRENT = 1000


def create_account():
    print("\n--- Create New Account ---")
    
    while True:
        try:
            acc_no = int(input("Enter Account Number : "))
        except ValueError:
            print("Invalid! Enter a numeric account number.")
            continue
        if account_exists(acc_no):
            print("Account number already exists. Try a different one.")
        else:
            break

    name = input("Enter Account Holder Name : ").strip()

    while True:
        acc_type = input("Enter Account Type [C/S] : ").strip().upper()
        if acc_type in ('C', 'S'):
            break
        print("Invalid type. Enter C for Current or S for Saving.")

    min_deposit = MIN_SAVING if acc_type == 'S' else MIN_CURRENT
    while True:
        try:
            deposit = float(input(f"Enter Initial Deposit (minimum {min_deposit}) : "))
        except ValueError:
            print("Invalid amount.")
            continue
        if deposit < min_deposit:
            print(f"Minimum deposit for {'Saving' if acc_type == 'S' else 'Current'} account is {min_deposit}.")
        else:
            break

    acc = Account(acc_no, name, acc_type, deposit)
    add_account(acc)
    print("\nAccount Created Successfully!")


def deposit_amount():
    print("\n--- Deposit Amount ---")
    try:
        acc_no = int(input("Enter Account Number : "))
    except ValueError:
        print("Invalid account number.")
        return

    acc = get_account(acc_no)
    if not acc:
        print("Account not found.")
        return

    try:
        amount = float(input("Enter Amount to Deposit : "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Deposit amount must be positive.")
        return

    acc.deposit += amount
    update_account(acc)
    print(f"Deposited {amount:.2f}. New Balance : {acc.deposit:.2f}")


def withdraw_amount():
    print("\n--- Withdraw Amount ---")
    try:
        acc_no = int(input("Enter Account Number : "))
    except ValueError:
        print("Invalid account number.")
        return

    acc = get_account(acc_no)
    if not acc:
        print("Account not found.")
        return

    try:
        amount = float(input("Enter Amount to Withdraw : "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Withdrawal amount must be positive.")
        return

    min_balance = MIN_SAVING if acc.acc_type == 'S' else MIN_CURRENT
    if acc.deposit - amount < min_balance:
        print(f"Cannot withdraw. Minimum balance of {min_balance} must be maintained.")
        return

    acc.deposit -= amount
    update_account(acc)
    print(f"Withdrawn {amount:.2f}. New Balance : {acc.deposit:.2f}")


def balance_enquiry():
    print("\n--- Balance Enquiry ---")
    try:
        acc_no = int(input("Enter Account Number : "))
    except ValueError:
        print("Invalid account number.")
        return

    acc = get_account(acc_no)
    if acc:
        acc.show()
    else:
        print("Account not found.")


def display_all():
    print("\n--- All Account Holders ---")
    accounts = load_accounts()
    if not accounts:
        print("No records found.")
        return
    print(f"{'Acc No':<15}{'Name':<25}{'Type':<10}{'Balance'}")
    print("-" * 55)
    for acc in accounts:
        acc.report()


def close_account():
    print("\n--- Close Account ---")
    try:
        acc_no = int(input("Enter Account Number to Delete : "))
    except ValueError:
        print("Invalid account number.")
        return

    if not account_exists(acc_no):
        print("Account not found.")
        return

    confirm = input(f"Are you sure you want to delete account {acc_no}? [Y/N] : ").strip().upper()
    if confirm == 'Y':
        delete_account(acc_no)
        print("Account deleted successfully.")
    else:
        print("Operation cancelled.")


def modify_account():
    print("\n--- Modify Account ---")
    try:
        acc_no = int(input("Enter Account Number to Modify : "))
    except ValueError:
        print("Invalid account number.")
        return

    acc = get_account(acc_no)
    if not acc:
        print("Account not found.")
        return

    print("Press Enter to keep current value.")
    name = input(f"Name [{acc.name}] : ").strip()
    if name:
        acc.name = name

    acc_type = input(f"Type [{acc.acc_type}] (C/S) : ").strip().upper()
    if acc_type in ('C', 'S'):
        acc.acc_type = acc_type

    update_account(acc)
    print("Account updated successfully.")