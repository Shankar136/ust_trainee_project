"""Inheritance and mixin exercises."""


class TagMixin:
    """Provide reusable tagging behaviour."""

    def add_tag(self, tag: str) -> None:
        self.__dict__.setdefault("_tags", []).append(tag)

    def tags(self) -> list[str]:
        return list(getattr(self, "_tags", []))

    def __repr__(self) -> str:
        return f"TagMixin(tags={self.tags()!r})"


class Vehicle:
    """Represent a vehicle."""

    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    def describe(self) -> str:
        return f"{self.make} {self.model}"

    def __repr__(self) -> str:
        return f"Vehicle({self.make!r}, {self.model!r})"


class ElectricVehicle(TagMixin, Vehicle):
    """Represent an electric vehicle."""

    def __init__(self, make: str, model: str, battery_kwh: int) -> None:
        super().__init__(make, model)
        self.battery_kwh = battery_kwh

    def describe(self) -> str:
        return f"{super().describe()} | {self.battery_kwh} kWh battery"

    def __repr__(self) -> str:
        return f"ElectricVehicle({self.make!r}, {self.model!r}, {self.battery_kwh})"


class ElectricScooter(ElectricVehicle):
    """Represent an electric scooter."""

    def __init__(
        self, make: str, model: str, battery_kwh: int, max_speed: int
    ) -> None:
        super().__init__(make, model, battery_kwh)
        self.max_speed = max_speed

    def describe(self) -> str:
        return f"{super().describe()} | max {self.max_speed} km/h"

    def __repr__(self) -> str:
        return (
            f"ElectricScooter({self.make!r}, {self.model!r}, "
            f"{self.battery_kwh}, {self.max_speed})"
        )


# Task 1: Vehicle hierarchy.
scooter = ElectricScooter("Ather", "450X", 3, 90)

print(scooter.describe())
print(repr(scooter))

print(isinstance(scooter, Vehicle))
print(isinstance(scooter, ElectricVehicle))
print(isinstance(scooter, ElectricScooter))

print(ElectricScooter.__mro__)


# Task 2: Mixin.
ev = ElectricVehicle("Tesla", "Model 3", 60)

ev.add_tag("electric")
ev.add_tag("eco-friendly")

print("Tags:", ev.tags())

vehicle = Vehicle("Honda", "City")
print("Vehicle has add_tag:", hasattr(vehicle, "add_tag"))

print(ElectricVehicle.__mro__)

# Lookup order:
# ElectricVehicle -> TagMixin -> Vehicle -> object.
# Python finds add_tag() inside TagMixin.

# Reflection:
# Consider class C(A, B), where A and B inherit from object.
# When a method in A calls super() on a C instance,
# it searches B next instead of A's direct parent, object.
# Therefore, super() follows the MRO.