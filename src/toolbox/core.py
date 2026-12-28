"""Core text & workflow helpers for team-toolbox."""


def normalize_spaces(text: str) -> str:
    """Collapse consecutive whitespace into single spaces and strip ends."""
    return " ".join(text.split())


def format_badge(label: str, status: str) -> str:
    """Format a status badge as '[STATUS] label'."""
    norm_label = normalize_spaces(label)
    norm_status = status.strip().upper()
    if not norm_label or not norm_status:
        raise ValueError("label and status must be non-empty")
    return f"[{norm_status}] {norm_label}"
