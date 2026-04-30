import logging

# Constants for error messages to improve maintainability and readability
ERROR_NEGATIVE_INITIAL_BALANCE = "Initial balance cannot be negative."
ERROR_DEPOSIT_AMOUNT_INVALID = "Deposit amount must be positive."
ERROR_WITHDRAWAL_AMOUNT_INVALID = "Withdrawal amount must be positive."
ERROR_INSUFFICIENT_FUNDS = "Insufficient funds."

# Constants for currency formatting
CURRENCY_SYMBOL = "$"
DECIMAL_PLACES = 2

class InvalidAmountError(Exception):
    pass

class InsufficientFundsError(Exception):
    pass

class NegativeInitialBalanceError(Exception):
    pass

class BankAccount:
    """
    Represents a bank account with basic operations like deposit and withdrawal.
    """
    def __init__(self, account_number: str, owner_name: str, initial_balance: float = 0.0):
        if initial_balance < 0:
            raise NegativeInitialBalanceError(ERROR_NEGATIVE_INITIAL_BALANCE)
        self.account_number = account_number
        self.owner_name = owner_name
        self._account_balance = initial_balance

    @property
    def balance(self) -> float:
        """Gets the current account balance."""
        return self._account_balance

    def deposit(self, amount: float) -> None:
        """
        Deposits the specified amount into the account.
        
        Raises:
            ValueError: If the amount is not positive.
        """
        self._validate_amount(amount)
        self._account_balance += amount
        logging.info(f"Deposited ${amount:.2f}")

    def withdraw(self, amount: float) -> None:
        """
        Withdraws the specified amount from the account.
        
        Raises:
            ValueError: If the amount is not positive or exceeds the balance.
        """
        self._validate_amount(amount)
        if amount > self._account_balance:
            raise InsufficientFundsError(ERROR_INSUFFICIENT_FUNDS)
        self._account_balance -= amount

    def _validate_amount(self, amount: float) -> None:
        if amount <= 0:
            raise InvalidAmountError(ERROR_DEPOSIT_AMOUNT_INVALID)

    def get_account_summary(self) -> str:
        """Returns a summary of the account details."""
        return f"Account {self.account_number}: {self.owner_name}, Balance: {self._account_balance:.{DECIMAL_PLACES}f}"

    def __str__(self) -> str:
        return self.get_account_summary()

class BankManager:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number: str, owner_name: str, initial_balance: float = 0.0) -> BankAccount:
        """Creates and returns a new bank account."""
        if initial_balance < 0:
            raise NegativeInitialBalanceError(ERROR_NEGATIVE_INITIAL_BALANCE)
        account = BankAccount(account_number, owner_name, initial_balance)
        self.accounts[account_number] = account
        return account

    def get_account(self, account_number: str) -> BankAccount:
        """Returns the account object for the given account number."""
        return self.accounts.get(account_number)

    def list_accounts(self) -> list:
        """Returns a list of all account numbers."""
        return list(self.accounts.keys())

    def deposit(self, account_number: str, amount: float) -> None:
        """Performs a deposit for the given account."""
        if account := self.get_account(account_number):
            account.deposit(amount)
        else:
            raise ValueError(f"Account {account_number} not found.")

    def withdraw(self, account_number: str, amount: float) -> None:
        """Performs a withdrawal for the given account."""
        if account := self.get_account(account_number):
            account.withdraw(amount)
        else:
            raise ValueError(f"Account {account_number} not found.")

def create_sample_account() -> BankAccount:
    """Creates and returns a sample bank account for demonstration."""
    return BankAccount("123456789", "John Doe", 100.0)

def display_account_info(account: BankAccount) -> None:
    """Displays the account summary."""
    print(account.get_account_summary())

def perform_deposit(account: BankAccount, amount: float) -> None:
    """Performs a deposit and displays the result."""
    account.deposit(amount)
    print(f"Deposited ${amount:.2f}. New balance: ${account.balance:.2f}")

def perform_withdrawal(account: BankAccount, amount: float) -> None:
    """Performs a withdrawal and displays the result."""
    account.withdraw(amount)
    print(f"Withdrew ${amount:.2f}. New balance: ${account.balance:.2f}")

def handle_operation_error(error: ValueError) -> None:
    """Handles and displays operation errors."""
    print(f"Error: {error}")

def main() -> None:
    """Main entry point for the bank application demo."""
    account = create_sample_account()
    display_account_info(account)
    # ... rest of demo

# Example usage
if __name__ == "__main__":
    main()