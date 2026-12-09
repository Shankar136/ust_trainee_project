"""Class and instance exercises."""


class Book:
    """Represent a book with its details."""

    def __init__(self, title: str, author: str, pages: int) -> None:
        """Initialize book attributes."""
        self.title = title
        self.author = author
        self.pages = pages

    def describe(self) -> str:
        """Return the book description."""
        return f"{self.title} by {self.author} - {self.pages} pages"


b1 = Book("Fluent Python", "Ramalho", 792)
b2 = Book("Clean Code", "Robert Martin", 464)
b3 = Book("Python Crash Course", "Eric Matthes", 544)

print(b1.__dict__)
print(b2.__dict__)
print(b3.__dict__)

# Demonstrate instance independence.
b1.pages = 800

print("Book 1:", b1.pages)
print("Book 2:", b2.pages)
print("Book 3:", b3.pages)

# Two ways of calling a method.
print(b1.describe())
print(Book.describe(b1))

# Both method calls produce identical output.
# Python automatically passes the instance as self.


# Demonstrate the missing self error.
class BrokenBook:
    """Demonstrate an incorrectly defined method."""

    def describe() -> str:
        """Return a description."""
        return "Book description"


try:
    BrokenBook().describe()
except TypeError as error:
    print("TypeError:", error)


# Fixed version.
class FixedBook:
    """Demonstrate a correctly defined method."""

    def describe(self) -> str:
        """Return a description."""
        return "Book description"


print(FixedBook().describe())

# Error:
# TypeError: BrokenBook.describe() takes 0 positional arguments
# but 1 was given.

# Python automatically passes the instance as self.
# The broken method accepts no parameters, causing TypeError.

# Reflection:
# A class combines data and behaviour through methods.
# It also provides a reusable blueprint for creating
# independent objects with consistent attributes.
# A plain dictionary only stores data.
