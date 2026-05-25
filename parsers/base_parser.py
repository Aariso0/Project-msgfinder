"""Base parser types."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ParsedMessage:
    sender: str
    text: str
    sent_at: datetime | None = None
    source: str = "unknown"


class BaseParser(ABC):
    """Contract for message and knowledge parsers."""

    @abstractmethod
    def parse(self, path: str) -> list[ParsedMessage]:
        """Parse messages from a local path."""

