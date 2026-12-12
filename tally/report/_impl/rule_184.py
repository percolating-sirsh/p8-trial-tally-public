"""Rule 184 of report."""


def rule_184(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 184000)
