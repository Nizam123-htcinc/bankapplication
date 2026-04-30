from __future__ import annotations

from .exceptions import (
    AccountAlreadyExistsError,
    AccountNotFoundError,
    InsufficientFundsError,
    InvalidAmountError,
    NegativeInitialBalanceError,
)
from .models import BankAccount
from .repository import AccountRepository


class AccountService:
    """Service layer for bank account operations."""

    def __init__(self, repository: AccountRepository | None = None) -> None:
        self._repository = repository or AccountRepository()

    def create_account(self, account_number: str, owner_name: str, initial_balance: float = 0.0) -> BankAccount:
        self._validate_initial_balance(initial_balance)
        if self._repository.exists(account_number):
            raise AccountAlreadyExistsError(f"Account {account_number} already exists.")

        account = BankAccount(account_number=account_number, owner_name=owner_name, balance=initial_balance)
        self._repository.add(account)
        return account

    def list_accounts(self) -> list[BankAccount]:
        return self._repository.get_all()

    def get_account(self, account_number: str) -> BankAccount:
        return self._repository.get_by_number(account_number)

    def deposit(self, account_number: str, amount: float) -> None:
        self._validate_amount(amount)
        account = self.get_account(account_number)
        account.deposit(amount)

    def withdraw(self, account_number: str, amount: float) -> None:
        self._validate_amount(amount)
        account = self.get_account(account_number)
        self._validate_funds(account, amount)
        account.withdraw(amount)

    def _validate_initial_balance(self, initial_balance: float) -> None:
        if initial_balance < 0:
            raise NegativeInitialBalanceError("Initial balance cannot be negative.")

    def _validate_amount(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError("Amount must be greater than zero.")

    def _validate_funds(self, account: BankAccount, amount: float) -> None:
        if amount > account.balance:
            raise InsufficientFundsError("Insufficient funds for withdrawal.")
