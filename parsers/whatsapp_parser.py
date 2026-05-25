"""WhatsApp text export parser."""

import re
from datetime import datetime
from pathlib import Path

from parsers.base_parser import BaseParser, ParsedMessage

MESSAGE_PATTERN = re.compile(
    r"^(?P<date>\d{1,2}/\d{1,2}/\d{2,4}),?\s+"
    r"(?P<time>\d{1,2}:\d{2}(?:\s?[AP]M)?)\s+-\s+"
    r"(?P<sender>[^:]+):\s+(?P<text>.*)$"
)


class WhatsAppParser(BaseParser):
    """Parse basic WhatsApp `.txt` exports."""

    def parse(self, path: str) -> list[ParsedMessage]:
        export_path = Path(path)
        messages: list[ParsedMessage] = []
        for line in export_path.read_text(encoding="utf-8").splitlines():
            match = MESSAGE_PATTERN.match(line)
            if not match:
                continue
            messages.append(
                ParsedMessage(
                    sender=match.group("sender").strip(),
                    text=match.group("text").strip(),
                    sent_at=_parse_datetime(match.group("date"), match.group("time")),
                    source="whatsapp",
                )
            )
        return messages


def _parse_datetime(date_value: str, time_value: str) -> datetime | None:
    for fmt in ("%d/%m/%Y %H:%M", "%d/%m/%y %H:%M", "%m/%d/%Y %I:%M %p", "%m/%d/%y %I:%M %p"):
        try:
            return datetime.strptime(f"{date_value} {time_value.upper()}", fmt)
        except ValueError:
            continue
    return None

