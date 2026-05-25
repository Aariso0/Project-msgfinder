"""Base connector contract."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class OutgoingMessage:
    contact: str
    text: str


class BaseConnector(ABC):
    """Contract for message integrations."""

    @abstractmethod
    def send_message(self, message: OutgoingMessage) -> None:
        """Send a message through the integration."""

    @abstractmethod
    def fetch_messages(self) -> list[dict]:
        """Fetch recent messages from the integration."""

