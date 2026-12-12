"""Rule 44 of report."""


def rule_044(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 44000)
