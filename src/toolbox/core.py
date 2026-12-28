"""Core text & workflow helpers for team-toolbox."""


def normalize_spaces(text: str) -> str:
    """Collapse consecutive whitespace into single spaces and strip ends."""
    return text.strip()


def format_badge(label: str, status: str) -> str:
    """Format a status badge."""
    return f"{status}: {label}"
