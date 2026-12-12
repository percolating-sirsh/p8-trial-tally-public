"""Rule 236 of report."""


def rule_236(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 236000)
