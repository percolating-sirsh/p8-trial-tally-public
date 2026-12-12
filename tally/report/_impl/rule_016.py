"""Rule 16 of report."""


def rule_016(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 16000)
