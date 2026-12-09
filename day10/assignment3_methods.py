"""Methods and object behaviour exercises."""


class ShoppingCart:
    """Manage shopping cart items."""

    def __init__(self) -> None:
        """Initialize an empty cart."""
        self._items: list[tuple[str, float]] = []

    def add(self, name: str, price: float) -> None:
        """Add an item to the cart."""
        self._items.append((name, price))

    def remove(self, name: str) -> bool:
        """Remove an item by name."""
        for i, (item, _) in enumerate(self._items):
            if item == name:
                self._items.pop(i)
                return True
        return False

    def total(self) -> float:
        """Calculate the total price."""
        return sum(price for _, price in self._items)

    def receipt(self) -> str:
        """Return the cart receipt."""
        return f"Items: {len(self._items)} | Total: ₹{self.total():,.2f}"

    def apply_discount(self, percent: float) -> None:
        """Apply a discount to all cart items."""
        self._items = [
            (name, price * (1 - percent / 100)) for name, price in self._items
        ]

    def is_empty(self) -> bool:
        """Check whether the cart is empty."""
        return not self._items


cart = ShoppingCart()

cart.add("Keyboard", 800.0)
cart.add("Mouse", 350.0)
cart.add("USB Cable", 150.0)

print("Before removal:", cart.receipt())
print("Removed:", cart.remove("USB Cable"))
print(cart.receipt())


def format_currency(amount: float) -> str:
    """Format an amount as currency."""
    return f"₹{amount:,.2f}"


print("Empty cart:", cart.is_empty())

cart.apply_discount(10)

print("Discounted total:", format_currency(cart.total()))
print(cart.receipt())

# Method vs free function:
# apply_discount() is a method because it modifies cart items.
# is_empty() is a method because it checks cart state.
# format_currency() is a free function because it needs no object state.

# Reflection:
# Recomputing total avoids outdated cached values.
# Caching total improves performance for repeated calculations.
