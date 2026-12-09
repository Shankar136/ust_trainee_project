"""List methods demonstration."""


def demonstrate_methods() -> None:
    """Demonstrate common list methods.

    Returns:
        None.
    """
    scores = [85, 42, 91, 67, 78, 55, 96]
    print("Original:", scores)

    scores.append(88)
    print("Append:", scores)

    scores.insert(0, 100)
    print("Insert:", scores)

    scores.extend([72, 65])
    print("Extend:", scores)

    scores.remove(42)
    print("Remove:", scores)

    scores.pop()
    print("Pop:", scores)

    scores.pop(0)
    print("Pop first:", scores)

    print("Index of 91:", scores.index(91))
    print("Count of 85:", scores.count(85))

    backup = scores.copy()
    backup.clear()

    print("Cleared copy:", backup)
    print("Original unchanged:", scores)


demonstrate_methods()

# Bug A: sort() returns None.
# Fix 1: Sort the original list in place.
names = ["Charlie", "Alice", "Bob"]
names.sort()
sorted_names = names
print("Fix A1:", sorted_names)

# Fix 2: sorted() returns a new list.
names = ["Charlie", "Alice", "Bob"]
sorted_names = sorted(names)
print("Fix A2:", sorted_names)

# Bug B: append() returns None.
# Fix: Append directly and print the original list.
data = [1, 2, 3]
data.append(4)
print("Fix B:", data)

# Bug C: reverse() returns None.
# Fix: Reverse directly and print the original list.
items = [5, 3, 1, 4, 2]
items.reverse()
print("Fix C:", items)

# Reflection:
# Methods such as append(), sort() and reverse() return None
# to indicate that they modify the original list.
# Returning the list could cause confusion about whether
# a new list was created or the original was modified.
