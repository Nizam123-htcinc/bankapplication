class BankAppError(Exception):
    """Base exception for bank application errors."""


class InvalidAmountError(BankAppError):
    """Raised when the deposit or withdrawal amount is invalid."""


class InsufficientFundsError(BankAppError):
    """Raised when an account does not have enough balance."""


class NegativeInitialBalanceError(BankAppError):
    """Raised when an account is created with a negative balance."""


class AccountAlreadyExistsError(BankAppError):
    """Raised when an account with the same number already exists."""


class AccountNotFoundError(BankAppError):
    """Raised when an account cannot be found."""
