"""Rule 256 of report."""


def rule_256(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 256000)
