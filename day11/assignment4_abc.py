"""Abstract base class exercises."""

from abc import ABC, abstractmethod


class Notifier(ABC):
    """Define the notification contract."""

    @abstractmethod
    def send(self, message: str) -> bool:
        ...

    @abstractmethod
    def channel_name(self) -> str:
        ...

    def deliver(self, message: str) -> bool:
        print(f"via {self.channel_name()}")
        return self.send(message)

    def __repr__(self) -> str:
        return "Notifier()"


class EmailNotifier(Notifier):
    """Send email notifications."""

    def send(self, message: str) -> bool:
        print(f"Email: {message}")
        return True

    def channel_name(self) -> str:
        return "email"

    def __repr__(self) -> str:
        return "EmailNotifier()"


class SMSNotifier(Notifier):
    """Send SMS notifications."""

    def send(self, message: str) -> bool:
        print(f"SMS: {message}")
        return True

    def channel_name(self) -> str:
        return "sms"

    def __repr__(self) -> str:
        return "SMSNotifier()"


class PushNotifier(Notifier):
    """Incomplete notifier for demonstration."""

    def channel_name(self) -> str:
        return "push"

    def __repr__(self) -> str:
        return "PushNotifier()"


print(EmailNotifier().deliver("Sprint review at 3pm"))
print(SMSNotifier().deliver("Meeting reminder"))

try:
    PushNotifier()
except TypeError as error:
    print("TypeError:", error)


def broadcast(notifiers: list[Notifier], message: str) -> int:
    """Deliver notifications and count successful deliveries."""
    return sum(n.deliver(message) for n in notifiers)


notifiers = [EmailNotifier(), SMSNotifier()]

print("Successful deliveries:", broadcast(notifiers, "Training completed"))

# TypeError demonstration:
# TypeError: Can't instantiate abstract class PushNotifier
# without an implementation for abstract method 'send'

# Unlike Day 10's duck typing, ABCs enforce the implementation
# of required abstract methods before object creation.

# Reflection:
# In a production notification system, an incomplete notifier
# can be detected during application startup.
# This prevents failures later when important messages are sent.