from __future__ import annotations

from dataclasses import dataclass


@dataclass
class BankAccount:
    account_number: str
    owner_name: str
    balance: float = 0.0

    def __post_init__(self) -> None:
        if self.balance < 0:
            raise ValueError("Account balance cannot be negative.")
        if not self.account_number.strip():
            raise ValueError("Account number is required.")
        if not self.owner_name.strip():
            raise ValueError("Owner name is required.")

    def deposit(self, amount: float) -> None:
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        self.balance -= amount

    def summary(self) -> str:
        return f"Account {self.account_number}: {self.owner_name}, Balance: ${self.balance:.2f}"
