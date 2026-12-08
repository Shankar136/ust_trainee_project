"""Environment setup and object model."""

import sys
import pip


def print_environment_info() -> None:
    """Display environment details."""
    print("Python:", sys.version.split()[0])
    print("pip:", pip.__version__)
    print("Environment active:", sys.prefix != sys.base_prefix)


def demonstrate_labels() -> None:
    """Demonstrate shared references."""
    a = [1, 2, 3]
    b = a
    print("Same object:", id(a) == id(b))
    a[0] = 99  # Both names refer to the same list.
    print(a, b)


def append_to_batch(name: str, batch: list = []) -> list:
    """Demonstrate mutable default bug."""
    batch.append(name)
    return batch


def append_to_batch_fixed(name: str, batch: list | None = None) -> list:
    """Append a name using a fresh default list."""
    if batch is None:
        batch = []
    batch.append(name)
    return batch


print_environment_info()
demonstrate_labels()
print(append_to_batch("Alice"))
print(append_to_batch("Bob"))
print(append_to_batch_fixed("Alice"))
print(append_to_batch_fixed("Bob"))
