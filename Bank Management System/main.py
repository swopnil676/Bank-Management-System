from operations import (
    create_account, deposit_amount, withdraw_amount,
    balance_enquiry, display_all, close_account, modify_account
)


def intro():
    print("\n" + "=" * 40)
    print("      BANK MANAGEMENT SYSTEM")
    print("=" * 40)
    input("Press Enter to Continue...")


def menu():
    print("\n\t--- MAIN MENU ---")
    print("\t1. New Account")
    print("\t2. Deposit Amount")
    print("\t3. Withdraw Amount")
    print("\t4. Balance Enquiry")
    print("\t5. All Account Holders")
    print("\t6. Close an Account")
    print("\t7. Modify an Account")
    print("\t8. Exit")


def main():
    intro()
    while True:
        menu()
        ch = input("\tSelect Option (1-8) : ").strip()

        if ch == '1':
            create_account()
        elif ch == '2':
            deposit_amount()
        elif ch == '3':
            withdraw_amount()
        elif ch == '4':
            balance_enquiry()
        elif ch == '5':
            display_all()
        elif ch == '6':
            close_account()
        elif ch == '7':
            modify_account()
        elif ch == '8':
            print("\nThanks for using Bank Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-8.")


if __name__ == "__main__":
    main()