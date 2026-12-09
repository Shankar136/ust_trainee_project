"""Instance and class attribute exercises."""


class BankAccount:
    """Represent a bank account."""

    interest_rate: float = 0.03

    def __init__(self, owner: str, balance: float) -> None:
        """Initialize account details."""
        self.owner = owner
        self.balance = balance


a = BankAccount("Alice", 10000.0)
b = BankAccount("Bob", 15000.0)

print("Initial rates:", a.interest_rate, b.interest_rate)

# Change the shared class attribute.
BankAccount.interest_rate = 0.04

print("Updated rates:", a.interest_rate, b.interest_rate)

# Shadow the class attribute on one instance.
a.interest_rate = 0.05

print("Alice:", a.interest_rate)
print("Bob:", b.interest_rate)
print(a.__dict__)

# Python checks instance attributes first and then class attributes.
# Alice has her own interest rate, while Bob uses the class rate.


# Incorrect version: shared mutable class attribute.
class Playlist:
    """Demonstrate the shared list problem."""

    songs: list[str] = []


p1 = Playlist()
p2 = Playlist()

p1.songs.append("Song A")

print("Buggy Playlist 1:", p1.songs)
print("Buggy Playlist 2:", p2.songs)

# Bug: Playlist 2 also contains Song A because
# both instances share the same list.


# Corrected version.
class Playlist:
    """Maintain an independent song list."""

    def __init__(self) -> None:
        """Initialize an independent list."""
        self.songs: list[str] = []


p1 = Playlist()
p2 = Playlist()

p1.songs.append("Song A")

print("Fixed Playlist 1:", p1.songs)
print("Fixed Playlist 2:", p2.songs)

# Both mutable class attributes and mutable default arguments
# can reuse the same object instead of creating a fresh one.

# Reflection:
# Assigning obj.attr creates or updates an instance attribute.
# Calling append() modifies the existing list.
# If the list belongs to the class, all instances sharing
# that list can observe the modification.
