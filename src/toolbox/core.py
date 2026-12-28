"""Core text & workflow helpers for team-toolbox."""


def normalize_spaces(text: str) -> str:
    """Collapse consecutive whitespace into single spaces and strip ends."""
    return " ".join(text.split())


def parse_tags(raw: str) -> list[str]:
    """Placeholder tag parser."""
    return raw.split(",")
