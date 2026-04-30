from __future__ import annotations

from typing import List, Optional

from .models import BankAccount
from .exceptions import AccountAlreadyExistsError, AccountNotFoundError


class AccountRepository:
    """In-memory repository for storing bank accounts."""

    def __init__(self) -> None:
        self._accounts: List[BankAccount] = []

    def add(self, account: BankAccount) -> None:
        if self.exists(account.account_number):
            raise AccountAlreadyExistsError(f"Account {account.account_number} already exists.")
        self._accounts.append(account)

    def get_by_number(self, account_number: str) -> BankAccount:
        account = self._find(account_number)
        if account is None:
            raise AccountNotFoundError(f"Account {account_number} not found.")
        return account

    def get_all(self) -> List[BankAccount]:
        return list(self._accounts)

    def exists(self, account_number: str) -> bool:
        return self._find(account_number) is not None

    def _find(self, account_number: str) -> Optional[BankAccount]:
        return next((account for account in self._accounts if account.account_number == account_number), None)
