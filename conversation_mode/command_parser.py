"""Parse spoken reply commands."""

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ReplyCommand:
    contact: str
    message: str


COMMAND_PATTERNS = (
    re.compile(r"^reply to (?P<contact>.+?) saying (?P<message>.+)$", re.IGNORECASE),
    re.compile(r"^reply to (?P<contact>.+?) tell(?:ing)? them (?P<message>.+)$", re.IGNORECASE),
    re.compile(r"^tell (?P<contact>.+?) (?P<message>.+)$", re.IGNORECASE),
)


def parse_reply_command(text: str) -> ReplyCommand | None:
    clean_text = " ".join(text.strip().split())
    for pattern in COMMAND_PATTERNS:
        match = pattern.match(clean_text)
        if match:
            return ReplyCommand(
                contact=match.group("contact").strip(),
                message=match.group("message").strip(),
            )
    return None

