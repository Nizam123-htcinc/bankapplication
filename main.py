from __future__ import annotations

from typing import Callable

from bank_app.exceptions import AccountNotFoundError, BankAppError
from bank_app.service import AccountService


def prompt_text(message: str) -> str:
    while True:
        text = input(message).strip()
        if text:
            return text
        print("Value cannot be empty. Please try again.")


def prompt_float(message: str) -> float:
    while True:
        value = input(message).strip()
        try:
            return float(value)
        except ValueError:
            print("Please enter a valid number.")


def display_menu() -> None:
    print("\nBank App Menu")
    print("1. Create account")
    print("2. List accounts")
    print("3. Show account details")
    print("4. Deposit")
    print("5. Withdraw")
    print("6. Exit")


def create_account(service: AccountService) -> None:
    account_number = prompt_text("Enter account number: ")
    owner_name = prompt_text("Enter owner name: ")
    initial_balance = prompt_float("Enter initial balance: ")

    try:
        account = service.create_account(account_number, owner_name, initial_balance)
        print(f"Account created: {account.summary()}")
    except BankAppError as error:
        print(f"Error: {error}")


def list_accounts(service: AccountService) -> None:
    accounts = service.list_accounts()
    if not accounts:
        print("No accounts found.")
        return

    print("\nAccounts:")
    for account in accounts:
        print(account.summary())


def show_account_details(service: AccountService) -> None:
    account_number = prompt_text("Enter account number: ")
    try:
        account = service.get_account(account_number)
        print(account.summary())
    except AccountNotFoundError as error:
        print(f"Error: {error}")


def deposit_to_account(service: AccountService) -> None:
    account_number = prompt_text("Enter account number: ")
    amount = prompt_float("Enter deposit amount: ")
    try:
        service.deposit(account_number, amount)
        account = service.get_account(account_number)
        print(f"Deposit successful. New balance: ${account.balance:.2f}")
    except BankAppError as error:
        print(f"Error: {error}")


def withdraw_from_account(service: AccountService) -> None:
    account_number = prompt_text("Enter account number: ")
    amount = prompt_float("Enter withdrawal amount: ")
    try:
        service.withdraw(account_number, amount)
        account = service.get_account(account_number)
        print(f"Withdrawal successful. New balance: ${account.balance:.2f}")
    except BankAppError as error:
        print(f"Error: {error}")


def main() -> None:
    service = AccountService()
    menu_actions: dict[str, Callable[[AccountService], None]] = {
        "1": create_account,
        "2": list_accounts,
        "3": show_account_details,
        "4": deposit_to_account,
        "5": withdraw_from_account,
    }

    while True:
        display_menu()
        choice = prompt_text("Choose an option: ")

        if choice == "6":
            print("Goodbye.")
            break

        action = menu_actions.get(choice)
        if action:
            action(service)
        else:
            print("Please choose a valid option.")


if __name__ == "__main__":
    main()
