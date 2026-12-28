"""Core text & workflow helpers for team-toolbox."""


def normalize_spaces(text: str) -> str:
    """Collapse consecutive whitespace into single spaces and strip ends."""
    return " ".join(text.split())


def get_env_flag(raw: str) -> bool:
    """Parse boolean flag string ('1'/'true' -> True, '0'/'false' -> False)."""
    norm = raw.strip().lower()
    if norm in ("1", "true"):
        return True
    if norm in ("0", "false"):
        return False
    raise ValueError(f"Invalid boolean flag: {raw!r}")
