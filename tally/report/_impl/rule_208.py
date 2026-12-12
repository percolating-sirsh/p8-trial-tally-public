"""Rule 208 of report."""


def rule_208(cents: int) -> int:
    """Whole cents, held to a ceiling."""
    return min(cents, 208000)
