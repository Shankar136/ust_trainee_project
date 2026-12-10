"""Dunder method exercises."""

from functools import total_ordering
from types import NotImplementedType


@total_ordering
class Money:
    """Represent money with a currency."""

    def __init__(self, amount: float, currency: str = "INR") -> None:
        self.amount = amount
        self.currency = currency

    def __repr__(self) -> str:
        return f"Money({self.amount!r}, {self.currency!r})"

    def __str__(self) -> str:
        symbol = "₹" if self.currency == "INR" else self.currency + " "
        return f"{symbol}{self.amount:.2f}"

    def __eq__(self, other: object) -> bool | NotImplementedType:
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other: object) -> bool | NotImplementedType:
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError("Cannot compare different currencies")
        return self.amount < other.amount


notes = [Money(250), Money(99.5), Money(1200)]

print(str(notes[0]))
print(notes)
print("Equal:", Money(250) == Money(250))
print("Different currency:", Money(250) == Money(250, "USD"))
print("Sorted:", sorted(notes))
print("Maximum:", max(notes))

try:
    print(Money(250) < Money(100, "USD"))
except ValueError as error:
    print("ValueError:", error)

class Wallet:
    """Store and manage Money objects."""

    def __init__(self) -> None:
        self._notes: list[Money] = []

    def add(self, m: Money) -> None:
        self._notes.append(m)

    def __len__(self) -> int:
        return len(self._notes)

    def __contains__(self, currency: str) -> bool:
        return any(m.currency == currency for m in self._notes)

    def __call__(self, currency: str) -> float:
        return sum(
            (m.amount for m in self._notes if m.currency == currency),
            0.0,
        )

    def __repr__(self) -> str:
        return f"Wallet(notes={self._notes!r})"


wallet = Wallet()

wallet.add(Money(250))
wallet.add(Money(99.5))
wallet.add(Money(1200))

print("Wallet:", repr(wallet))
print("Number of notes:", len(wallet))
print("INR available:", "INR" in wallet)
print("USD available:", "USD" in wallet)
print("Total INR:", wallet("INR"))

# Reflection:
# NotImplemented allows Python to try the other object's
# equality method before deciding the result.
# Returning False immediately prevents this opportunity.
# If neither supports equality, Python falls back to identity.