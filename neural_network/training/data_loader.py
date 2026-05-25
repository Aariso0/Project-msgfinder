"""Data loading helpers for training samples."""

import json
from pathlib import Path
from typing import Any


def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    """Load labeled message samples from a JSON Lines file."""
    sample_path = Path(path)
    if not sample_path.exists():
        return []

    samples: list[dict[str, Any]] = []
    with sample_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                samples.append(json.loads(line))
    return samples

