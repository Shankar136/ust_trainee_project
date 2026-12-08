"""Batch fee calculator using Decimal."""

from decimal import Decimal


def calculate_batch_fee(
    batch_size: int, rate: Decimal, discount_pct: Decimal = Decimal("0")
) -> Decimal:
    """Calculate the fee after discount."""
    if batch_size < 1 or not 0 <= discount_pct <= 100:
        raise ValueError("Invalid batch size or discount")

    return (batch_size * rate * (1 - discount_pct / 100)).quantize(Decimal("0.01"))


def split_fee(total: Decimal, num_parts: int) -> tuple[Decimal, Decimal]:
    """Split the fee into equal parts and remainder."""
    if num_parts < 1:
        raise ValueError("Invalid number of parts")

    return total // num_parts, total % num_parts


def format_inr(amount: Decimal) -> str:
    """Format the amount in Indian rupees."""
    return f"₹{amount:,.2f}"


fee = calculate_batch_fee(10, Decimal("1500"), Decimal("10"))
print("Total fee:", format_inr(fee))
print("Split fee:", split_fee(fee, 4))


def show_division_behaviour() -> None:
    """Compare true division and floor division."""
    print("Expression    /       //")

    for a, b in [(7, 2), (7, 3), (-7, 2), (-7, 3), (100, 3)]:
        # Floor division rounds towards negative infinity.
        print(f"{a}/{b:<10} {a / b:7.3f} {a // b:5}")


show_division_behaviour()
