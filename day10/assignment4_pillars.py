"""Encapsulation, abstraction and polymorphism exercises."""

import math


class Thermostat:
    """Manage temperature using a public interface."""

    def __init__(self) -> None:
        """Initialize temperature and history."""
        self._target: float = 20.0
        self.__history: list[float] = []

    def set_target(self, celsius: float) -> None:
        """Set a valid target temperature."""
        if not 5 <= celsius <= 30:
            raise ValueError("Temperature must be between 5 and 30")

        self._target = celsius
        self.__history.append(celsius)

    def status(self) -> str:
        """Return temperature status."""
        return f"Target: {self._target}°C " f"({len(self.__history)} changes recorded)"


t = Thermostat()

t.set_target(18.0)
t.set_target(21.0)
t.set_target(22.5)

print(t.status())

try:
    t.set_target(35.0)
except ValueError as error:
    print("ValueError:", error)

try:
    print(t.__history)
except AttributeError as error:
    print("AttributeError:", error)

print([name for name in dir(t) if "history" in name])

# Encapsulation protects internal state from accidental access.
# Abstraction exposes set_target() and status() to callers.
# __history is mangled as _Thermostat__history.
# Name mangling prevents accidental access, not deliberate access.


class Circle:
    """Represent a circle."""

    def __init__(self, radius: float) -> None:
        """Initialize a valid radius."""
        if radius <= 0:
            raise ValueError("Radius must be positive")
        self.radius = radius

    def area(self) -> float:
        """Calculate circle area."""
        return math.pi * self.radius**2

    def describe(self) -> str:
        """Describe the circle."""
        return f"Circle: Area = {self.area():.2f}"


class Rectangle:
    """Represent a rectangle."""

    def __init__(self, w: float, h: float) -> None:
        """Initialize valid dimensions."""
        if w <= 0 or h <= 0:
            raise ValueError("Dimensions must be positive")
        self.w = w
        self.h = h

    def area(self) -> float:
        """Calculate rectangle area."""
        return self.w * self.h

    def describe(self) -> str:
        """Describe the rectangle."""
        return f"Rectangle: Area = {self.area():.2f}"


class Triangle:
    """Represent a triangle."""

    def __init__(self, base: float, height: float) -> None:
        """Initialize valid dimensions."""
        if base <= 0 or height <= 0:
            raise ValueError("Dimensions must be positive")
        self.base = base
        self.height = height

    def area(self) -> float:
        """Calculate triangle area."""
        return 0.5 * self.base * self.height

    def describe(self) -> str:
        """Describe the triangle."""
        return f"Triangle: Area = {self.area():.2f}"


def total_area(shapes: list) -> float:
    """Calculate the combined area of shapes."""
    return round(sum(shape.area() for shape in shapes), 2)


shapes = [Circle(2), Rectangle(3, 4), Triangle(6, 2)]

for shape in shapes:
    print(shape.describe())

print("Total area:", total_area(shapes))

try:
    Circle(-2)
except ValueError as error:
    print("ValueError:", error)

# Reflection:
# Name mangling prevents accidental access to internal attributes.
# Developers can follow public interfaces without strict restrictions.
# On large teams, direct access to mangled attributes can bypass
# validation and create unexpected bugs.
