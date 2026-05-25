"""Strict allowlist checks for auto-reply contacts."""

import json
from pathlib import Path


def load_allowlist(path: str | Path) -> set[str]:
    allowlist_path = Path(path)
    if not allowlist_path.exists():
        return set()
    values = json.loads(allowlist_path.read_text(encoding="utf-8"))
    return {str(contact).strip().lower() for contact in values}


def is_allowed(contact: str, allowed_contacts: set[str]) -> bool:
    return contact.strip().lower() in allowed_contacts

