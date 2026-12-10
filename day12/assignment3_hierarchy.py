"""Custom exception hierarchy exercises."""


class BankError(Exception):
    """Base exception for banking operations."""


class InsufficientFundsError(BankError):
    """Raised when the account balance is insufficient."""

    def __init__(self, balance: float, requested: float) -> None:
        super().__init__(f"Balance {balance}, requested {requested}")
        self.balance = balance
        self.requested = requested


class InvalidAccountError(BankError):
    """Raised when an account does not exist."""

    def __init__(self, account_id: str) -> None:
        super().__init__(f"Unknown account {account_id!r}")
        self.account_id = account_id


class DailyLimitError(BankError):
    """Raised when the transfer limit is exceeded."""

    def __init__(self, limit: float) -> None:
        super().__init__(f"Daily limit exceeded: {limit}")
        self.limit = limit


def transfer(
    accounts: dict[str, float], src: str, dst: str, amount: float
) -> None:
    """Transfer money between accounts."""
    for account in (src, dst):
        if account not in accounts:
            raise InvalidAccountError(account)

    if amount <= 0:
        raise BankError("Transfer amount must be positive")

    if amount > 25000:
        raise DailyLimitError(25000)

    if amount > accounts[src]:
        raise InsufficientFundsError(accounts[src], amount)

    accounts[src] -= amount
    accounts[dst] += amount


accounts = {"A1": 10000.0, "A2": 5000.0}

transfer(accounts, "A1", "A2", 500)
print("After transfer:", accounts)

# Catch a specific exception.
try:
    transfer(accounts, "A1", "A2", 20000)
except InsufficientFundsError as e:
    print("Balance:", e.balance)
    print("Requested:", e.requested)

# Catch the exception family.
for dst, amount in [("XX", 500), ("A2", 30000)]:
    try:
        transfer(accounts, "A1", dst, amount)
    except BankError as e:
        print(f"{type(e).__name__}: {e}")


import traceback


class AccountDataError(BankError):
    """Raised when account data cannot be parsed."""


def load_accounts(text: str) -> dict[str, float]:
    """Parse account IDs and balances."""
    accounts = {}

    for line in text.splitlines():
        try:
            account_id, balance = line.split(":")
            accounts[account_id.strip()] = float(balance)
        except (ValueError, IndexError) as e:
            raise AccountDataError(f"Invalid account data: {line}") from e

    return accounts


# Valid account data.
print(load_accounts("A1:10000\nA2:5000"))

# Corrupt account data.
try:
    load_accounts("A1:abc")
except BankError as e:
    print(f"{type(e).__name__}: {e}")
    traceback.print_exc()

# Reflection:
# A shared BankError base class allows future developers
# to handle all banking exceptions with one handler.
# New exception subclasses can be added without changing
# existing exception handlers.        

