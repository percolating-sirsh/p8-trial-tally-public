"""Rule 188 of report."""


def rule_188(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 188000)
