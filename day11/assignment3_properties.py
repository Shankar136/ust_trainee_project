"""Property and temperature validation exercises."""


class Thermometer:
    """Represent temperature in Celsius."""

    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        return self._celsius * 9 / 5 + 32

    def __repr__(self) -> str:
        return f"Thermometer({self.celsius!r})"

    @classmethod
    def from_fahrenheit(cls, value: float) -> "Thermometer":
        """Create a thermometer from Fahrenheit."""
        return cls((value - 32) * 5 / 9)

    @staticmethod
    def is_freezing(celsius: float) -> bool:
        """Check whether the temperature is freezing."""
        return celsius <= 0


t = Thermometer(25.0)

print(repr(t))

# Existing attribute syntax works unchanged.
t.celsius = 37.0

print("Celsius:", t.celsius)
print("Fahrenheit:", t.fahrenheit)

try:
    t.celsius = -300
except ValueError as error:
    print("ValueError:", error)

try:
    t.fahrenheit = 100
except AttributeError as error:
    print("AttributeError:", error)

# The property adds validation without changing caller syntax.
# Fahrenheit is read-only because it has no setter.

class LabThermometer(Thermometer):
    """Represent a laboratory thermometer."""

    def __repr__(self) -> str:
        return f"LabThermometer({self.celsius!r})"


converted = Thermometer.from_fahrenheit(98.6)
print("Converted Celsius:", round(converted.celsius, 2))

print(Thermometer.is_freezing(-5))
print(t.is_freezing(25))

lab = LabThermometer.from_fahrenheit(212)

print(type(lab))
print(repr(lab))

# Using cls instead of Thermometer allows inherited
# constructors to create objects of the subclass.

# Reflection:
# An attribute should become a property when it needs
# validation or computation.
# A property should become a method when it requires
# arguments or performs an expensive operation.