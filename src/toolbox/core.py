"""Core text & workflow helpers for team-toolbox."""

import re


def normalize_spaces(text: str) -> str:
    """Collapse consecutive whitespace into single spaces and strip ends."""
    return " ".join(text.split())


def slugify(title: str) -> str:
    """Convert a title into a lowercase ASCII hyphenated slug."""
    lowered = title.lower()
    cleaned = re.sub(r"[^a-z0-9\s-]", "", lowered)
    return re.sub(r"[\s-]+", "-", cleaned).strip("-")
