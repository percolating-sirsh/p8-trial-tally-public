"""Rule 136 of report."""


def rule_136(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 136000)
